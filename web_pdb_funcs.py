"""مولّد تلقائياً — مكتبة web_pdb لـ APL.

مكتبة web_pdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية web_pdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEB_PDB_FUNCS = {
    "ويب_بدب_اسينسيو_سيرفير_اسينسيو_سيرفير": "web_pdb.asyncio_server.AsyncioServer",
    "ويب_بدب_اسينسيو_سيرفير_اسينسيو_سيرفير_إيقاف": "web_pdb.asyncio_server.AsyncioServer.stop",
    "ويب_بدب_اسينسيو_سيرفير_اسينسيو_سيرفير_برودكاست": "web_pdb.asyncio_server.AsyncioServer.broadcast",
    "ويب_بدب_اسينسيو_سيرفير_اسينسيو_سيرفير_شغّل": "web_pdb.asyncio_server.AsyncioServer.run",
    "ويب_بدب_بوست_مورتيم": "web_pdb.post_mortem",
    "ويب_بدب_بوفير_ثريد_ساف_بوفير": "web_pdb.buffer.ThreadSafeBuffer",
    "ويب_بدب_سيرفير_ادابتير_سيرفير_ادابتير": "web_pdb.server_adapter.ServerAdapter",
    "ويب_بدب_سيرفير_ادابتير_سيرفير_ادابتير_أغلق": "web_pdb.server_adapter.ServerAdapter.close",
    "ويب_بدب_سيرفير_ادابتير_سيرفير_ادابتير_سيرف_فوريفير": "web_pdb.server_adapter.ServerAdapter.serve_forever",
    "ويب_بدب_سيرفير_ادابتير_سيرفير_ادابتير_ويب_سوكيت_برودكاست": "web_pdb.server_adapter.ServerAdapter.web_socket_broadcast",
    "ويب_بدب_ضبط_تراك": "web_pdb.set_trace",
    "ويب_بدب_كاتش_بوست_مورتيم": "web_pdb.catch_post_mortem",
    "ويب_بدب_ويب_بدب": "web_pdb.WebPdb",
    "ويب_بدب_ويب_بدب_احذف_تراك": "web_pdb.WebPdb.remove_trace",
    "ويب_بدب_ويب_بدب_جلب_جلوبالس": "web_pdb.WebPdb.get_globals",
    "ويب_بدب_ويب_بدب_جلب_كورينت_فرام_بيانات": "web_pdb.WebPdb.get_current_frame_data",
    "ويب_بدب_ويب_بدب_جلب_لوكالس": "web_pdb.WebPdb.get_locals",
    "ويب_بدب_ويب_بدب_دو_ق": "web_pdb.WebPdb.do_q",
    "ويب_بدب_ويب_بدب_دو_كويت": "web_pdb.WebPdb.do_quit",
    "ويب_بدب_ويب_بدب_دو_ي": "web_pdb.WebPdb.do_i",
    "ويب_بدب_ويب_بدب_دو_يكسيت": "web_pdb.WebPdb.do_exit",
    "ويب_بدب_ويب_بدب_دو_ينسبيكت": "web_pdb.WebPdb.do_inspect",
    "ويب_بدب_ويب_بدب_ديسباتش_ريتورن": "web_pdb.WebPdb.dispatch_return",
    "ويب_بدب_ويب_بدب_ضبط_كونتينوي": "web_pdb.WebPdb.set_continue",
    "ويب_بدب_ويب_كونسول_ويب_كونسول": "web_pdb.web_console.WebConsole",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_أغلق": "web_pdb.web_console.WebConsole.close",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_اقرأ": "web_pdb.web_console.WebConsole.read",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_اكتب": "web_pdb.web_console.WebConsole.write",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_ريدلين": "web_pdb.web_console.WebConsole.readline",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_فلوش": "web_pdb.web_console.WebConsole.flush",
    "ويب_بدب_ويب_كونسول_ويب_كونسول_وريتيلين": "web_pdb.web_console.WebConsole.writeline",
}

WEB_PDB_CONSTS = {
}

IMPORT_MODULES = ['web_pdb', 'web_pdb.asyncio_server', 'web_pdb.buffer', 'web_pdb.server_adapter', 'web_pdb.web_console']
IMPORT_CHECK = r"(?<![\w.])(?:web_pdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEB_PDB_HELP = [
    "# web_pdb - مكتبة web_pdb للغة APL",
]

_WEB_PDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _web_pdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEB_PDB_CONSTS:
        return WEB_PDB_CONSTS[word]
    if word in WEB_PDB_FUNCS:
        return WEB_PDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEB_PDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEB_PDB_TOKEN.sub(_web_pdb_replace, text)
