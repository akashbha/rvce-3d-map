import { build } from 'esbuild';
import { mkdir, readFile, writeFile } from 'node:fs/promises';

const result = await build({
  entryPoints: ['src/campus.mjs'],
  bundle: true,
  format: 'esm',
  minify: true,
  write: false
});
const template = await readFile('src/wrapper.html', 'utf8');
const script = result.outputFiles[0].text.replaceAll('</script', '<\\/script');
await mkdir('dist', { recursive: true });
await writeFile('dist/index.html', template.replace('BUNDLE', () => script));
