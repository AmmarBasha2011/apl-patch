# مكتبة patch للغة APL

مكتبة patch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `patch`.

## التثبيت

```
عمار مكتبة تحميل patch
```

أو من داخل مشروعك:

```apl
استورد patch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `patch`، فلازم تكون متسطبة:

```
pip install patch
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 26، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باتش_باتش` | `patch.Patch` | دالة |
| `باتش_باتش_ضبط` | `patch.PatchSet` | دالة |
| `باتش_باتش_ضبط_ابلي` | `patch.PatchSet.apply` | دالة |
| `باتش_باتش_ضبط_اكتب_هونكس` | `patch.PatchSet.write_hunks` | دالة |
| `باتش_باتش_ضبط_باتش_تدفق` | `patch.PatchSet.patch_stream` | دالة |
| `باتش_باتش_ضبط_بارس` | `patch.PatchSet.parse` | دالة |
| `باتش_باتش_ضبط_ديفستات` | `patch.PatchSet.diffstat` | دالة |
| `باتش_باتش_ضبط_ريفيرت` | `patch.PatchSet.revert` | دالة |
| `باتش_باتش_ضبط_فرّغ` | `patch.PatchSet.dump` | دالة |
| `باتش_باتش_ضبط_فيندفيل` | `patch.PatchSet.findfile` | دالة |
| `باتش_باتش_ضبط_كان_باتش` | `patch.PatchSet.can_patch` | دالة |
| `باتش_باثستريب` | `patch.pathstrip` | دالة |
| `باتش_توستر` | `patch.tostr` | دالة |
| `باتش_سيتديبوج` | `patch.setdebug` | دالة |
| `باتش_فرومسترينج` | `patch.fromstring` | دالة |
| `باتش_فرومفيل` | `patch.fromfile` | دالة |
| `باتش_فرومورل` | `patch.fromurl` | دالة |
| `باتش_كستريب` | `patch.xstrip` | دالة |
| `باتش_كسنورمباث` | `patch.xnormpath` | دالة |
| `باتش_كسيسابس` | `patch.xisabs` | دالة |
| `باتش_مين` | `patch.main` | دالة |
| `باتش_نول_هاندلير` | `patch.NullHandler` | دالة |
| `باتش_نول_هاندلير_إنشاء_قفل` | `patch.NullHandler.createLock` | دالة |
| `باتش_نول_هاندلير_هاندل` | `patch.NullHandler.handle` | دالة |
| `باتش_نول_هاندلير_يميت` | `patch.NullHandler.emit` | دالة |
| `باتش_هونك` | `patch.Hunk` | دالة |
| `باتش_DIFF` | `patch.DIFF` | ثابت |
| `باتش_GIT` | `patch.GIT` | ثابت |
| `باتش_HG` | `patch.HG` | ثابت |
| `باتش_MIXED` | `patch.MIXED` | ثابت |
| `باتش_PLAIN` | `patch.PLAIN` | ثابت |
| `باتش_PY3K` | `patch.PY3K` | ثابت |
| `باتش_SVN` | `patch.SVN` | ثابت |
| `باتش_سوبفيرسيون` | `patch.SUBVERSION` | ثابت |
| `باتش_ميركوريال` | `patch.MERCURIAL` | ثابت |
