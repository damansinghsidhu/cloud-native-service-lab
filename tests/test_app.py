import unittest
from app import response
class AppTest(unittest.TestCase):
    def test_health(self): self.assertEqual(response("/healthz"),(200,{"status":"ok"}))
    def test_ready(self): self.assertEqual(response("/readyz")[0],200)
    def test_home(self): self.assertEqual(response("/")[1]["service"],"cloud-native-service-lab")
    def test_missing(self): self.assertEqual(response("/unknown")[0],404)

    def test_query_parameters(self):
        self.assertEqual(response("/healthz?probe=1"),(200,{"status":"ok"}))
        self.assertEqual(response("/unknown?next=/healthz")[0],404)

    def test_http_head(self):
        import http.client,threading
        from http.server import ThreadingHTTPServer
        from app import Handler
        with ThreadingHTTPServer(("127.0.0.1",0),Handler) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            try:
                conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
                conn.request("HEAD","/healthz")
                result=conn.getresponse()
                self.assertEqual(result.status,200)
                self.assertGreater(int(result.getheader("Content-Length")),0)
                self.assertEqual(result.read(),b"")
                conn.close()
            finally:
                server.shutdown(); thread.join()
