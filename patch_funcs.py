"""مولّد تلقائياً — مكتبة patch لـ APL.

مكتبة patch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية patch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATCH_FUNCS = {
    "باتش_باتش": "patch.Patch",
    "باتش_باتش_ضبط": "patch.PatchSet",
    "باتش_باتش_ضبط_ابلي": "patch.PatchSet.apply",
    "باتش_باتش_ضبط_اكتب_هونكس": "patch.PatchSet.write_hunks",
    "باتش_باتش_ضبط_باتش_تدفق": "patch.PatchSet.patch_stream",
    "باتش_باتش_ضبط_بارس": "patch.PatchSet.parse",
    "باتش_باتش_ضبط_ديفستات": "patch.PatchSet.diffstat",
    "باتش_باتش_ضبط_ريفيرت": "patch.PatchSet.revert",
    "باتش_باتش_ضبط_فرّغ": "patch.PatchSet.dump",
    "باتش_باتش_ضبط_فيندفيل": "patch.PatchSet.findfile",
    "باتش_باتش_ضبط_كان_باتش": "patch.PatchSet.can_patch",
    "باتش_باثستريب": "patch.pathstrip",
    "باتش_توستر": "patch.tostr",
    "باتش_سيتديبوج": "patch.setdebug",
    "باتش_فرومسترينج": "patch.fromstring",
    "باتش_فرومفيل": "patch.fromfile",
    "باتش_فرومورل": "patch.fromurl",
    "باتش_كستريب": "patch.xstrip",
    "باتش_كسنورمباث": "patch.xnormpath",
    "باتش_كسيسابس": "patch.xisabs",
    "باتش_مين": "patch.main",
    "باتش_نول_هاندلير": "patch.NullHandler",
    "باتش_نول_هاندلير_إنشاء_قفل": "patch.NullHandler.createLock",
    "باتش_نول_هاندلير_هاندل": "patch.NullHandler.handle",
    "باتش_نول_هاندلير_يميت": "patch.NullHandler.emit",
    "باتش_هونك": "patch.Hunk",
}

PATCH_CONSTS = {
    "باتش_DIFF": "patch.DIFF",
    "باتش_GIT": "patch.GIT",
    "باتش_HG": "patch.HG",
    "باتش_MIXED": "patch.MIXED",
    "باتش_PLAIN": "patch.PLAIN",
    "باتش_PY3K": "patch.PY3K",
    "باتش_SVN": "patch.SVN",
    "باتش_سوبفيرسيون": "patch.SUBVERSION",
    "باتش_ميركوريال": "patch.MERCURIAL",
}

IMPORT_MODULES = ['patch']
IMPORT_CHECK = r"(?<![\w.])(?:patch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATCH_HELP = [
    "# patch - مكتبة patch للغة APL",
]

_PATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _patch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATCH_CONSTS:
        return PATCH_CONSTS[word]
    if word in PATCH_FUNCS:
        return PATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATCH_TOKEN.sub(_patch_replace, text)
