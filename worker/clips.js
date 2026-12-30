// Safari on iPhone plays a clip only from a server that can send a part of it, and Cloudflare's
// static files always come whole. Only /video/* passes through here (see wrangler.jsonc).
export default {
  async fetch(request, env) {
    const whole = await env.ASSETS.fetch(request);
    if (whole.status !== 200) return whole;

    const headers = new Headers(whole.headers);
    headers.set("Accept-Ranges", "bytes");
    const asked = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("Range") || "");
    if (request.method !== "GET" || !asked || (!asked[1] && !asked[2])) return new Response(whole.body, { headers });

    const bytes = await whole.arrayBuffer();
    const size = bytes.byteLength;
    // "bytes=5-" is from there to the end; "bytes=-5" is the last five.
    const start = asked[1] ? Number(asked[1]) : Math.max(0, size - Number(asked[2]));
    const end = asked[1] && asked[2] ? Math.min(Number(asked[2]), size - 1) : size - 1;
    headers.delete("Content-Length");
    if (start > end) {
      headers.set("Content-Range", `bytes */${size}`);
      return new Response(null, { status: 416, headers });
    }
    headers.set("Content-Range", `bytes ${start}-${end}/${size}`);
    return new Response(bytes.slice(start, end + 1), { status: 206, headers });
  }
};
