// Sirve los videos por partes (Range): Safari en iPhone y Mac lo exige para reproducirlos.
// También manda http y www a https://cambioradical.cl. El resto lo entregan los archivos estáticos.
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.protocol === 'http:' || url.hostname.startsWith('www.')) {
      url.protocol = 'https:'; url.hostname = 'cambioradical.cl';
      return Response.redirect(url.toString(), 301);
    }
    if (!url.pathname.endsWith('.mp4')) return env.ASSETS.fetch(req);
    const res = await env.ASSETS.fetch(new Request(url.toString()));
    if (!res.ok) return res;
    const h = new Headers(res.headers), buf = await res.arrayBuffer(), n = buf.byteLength;
    h.set('Accept-Ranges', 'bytes'); h.set('Content-Type', 'video/mp4');
    const cuerpo = (b) => req.method === 'HEAD' ? null : b;
    const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('Range') || '');
    if (!m || (!m[1] && !m[2])) { h.set('Content-Length', n); return new Response(cuerpo(buf), { headers: h }); }
    const a = m[1] ? +m[1] : Math.max(0, n - +m[2]);
    const b = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
    if (a >= n || a > b) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${n}` } });
    h.set('Content-Range', `bytes ${a}-${b}/${n}`); h.set('Content-Length', b - a + 1);
    return new Response(cuerpo(buf.slice(a, b + 1)), { status: 206, headers: h });
  }
};
