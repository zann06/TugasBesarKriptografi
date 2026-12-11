const runtimeUrl = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
let runtime;

async function loadCrypto() {
  const { loadPyodide } = await import(runtimeUrl + 'pyodide.mjs');
  const pyodide = await loadPyodide({ indexURL: runtimeUrl });
  const modules = ['crypto_operations', 'modified_blowfish', 'random_lsb', 'metrics', 'browser_api'];
  await Promise.all([
    pyodide.loadPackage(['numpy', 'pillow']),
    ...modules.map(async (name) => {
      const response = await fetch(new URL('./python/' + name + '.py', import.meta.url));
      if (!response.ok) throw new Error('Gagal memuat modul ' + name);
      pyodide.FS.writeFile(name + '.py', await response.text());
    }),
  ]);

  return { pyodide, browserApi: pyodide.pyimport('browser_api') };
}

self.addEventListener('message', async ({ data: { id, mode, fields } }) => {
  let engine;
  try {
    runtime ??= loadCrypto();
    engine = await runtime;
  } catch (error) {
    runtime = undefined;
    console.error(error);
    self.postMessage({
      id,
      result: { success: false, error: 'Mesin Python gagal dimuat. Cek koneksi lalu coba lagi.' },
    });
    return;
  }

  let input;
  let output;
  try {
    const entries = await Promise.all(Object.entries(fields).map(async ([name, value]) => [
      name,
      value instanceof File ? (value.name ? new Uint8Array(await value.arrayBuffer()) : null) : value,
    ]));
    input = engine.pyodide.toPy(new Map(entries));
    output = engine.browserApi.process(mode, input);
    self.postMessage({
      id,
      result: output.toJs({ dict_converter: Object.fromEntries, create_pyproxies: false }),
    });
  } catch (error) {
    console.error(error);
    self.postMessage({
      id,
      result: { success: false, error: 'Gagal memproses permintaan. Coba lagi.' },
    });
  } finally {
    input?.destroy();
    output?.destroy();
  }
});
