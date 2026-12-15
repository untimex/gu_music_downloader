from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, patch, call
import asyncio
from gamdl.downloader.downloader_base import AppleMusicBaseDownloader as D
from gamdl.app.wrapper_manager import WrapperManager

class Retry(IsolatedAsyncioTestCase):

    def setUp(self):
        self.d = D.__new__(D)
        self.delay = patch('asyncio.sleep', new_callable=AsyncMock).start()
        self.addCleanup(patch.stopall)

    async def test_eight(self):
        d = self.d
        d._wrapper_request_once = AsyncMock(side_effect=[asyncio.IncompleteReadError(b'', None)] + ['ok'] * 8)
        self.assertEqual(await asyncio.gather(*(d.get_wrapper_song_m3u8_url(str(i)) for i in range(8))), ['ok'] * 8)
        self.delay.assert_awaited_once_with(2)
        self.assertEqual(d._wrapper_request_once.await_count, 9)

    async def test_limit(self):
        self.d._wrapper_request_once = AsyncMock(side_effect=ConnectionResetError)
        with self.assertRaises(ConnectionResetError):
            await self.d.get_wrapper_song_m3u8_url('1')
        self.assertEqual(self.delay.await_args_list, [call(2), call(5), call(10)])

    async def test_empty(self):
        self.d._wrapper_request_once = AsyncMock(return_value=None)
        self.assertIsNone(await self.d.get_wrapper_song_m3u8_url('1'))
        self.delay.assert_not_called()

    def test_hot(self):
        m = WrapperManager()
        with patch.object(m, '_ports_ready', return_value=True), patch('time.sleep') as wait:
            self.assertEqual(m.ensure_running('127.0.0.1:10022'), '127.0.0.1:10022')
            wait.assert_not_called()

    def test_cold(self):
        m = WrapperManager()
        with patch.object(m, '_ports_ready', side_effect=[False, False, True]), patch.object(m, '_docker_available', return_value=True), patch.object(m, '_list_wrapper_containers', return_value=['wrapper-latest-10022']), patch.object(m, '_start_container', return_value=True), patch('time.sleep') as wait:
            self.assertEqual(m.ensure_running('127.0.0.1:10022'), '127.0.0.1:10022')
            wait.assert_called_once_with(3)
