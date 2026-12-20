import json, shutil
from pathlib import Path

# Порядок = индекс выхода модели (Oxford-номер минус 1). Менять порядок нельзя.
CLASSES = [
    ("pink primrose", "Розовая примула"),
    ("hard-leaved pocket orchid", "Орхидея-башмачок"),
    ("canterbury bells", "Колокольчик средний"),
    ("sweet pea", "Душистый горошек"),
    ("english marigold", "Календула"),
    ("tiger lily", "Лилия тигровая"),
    ("moon orchid", "Фаленопсис"),
    ("bird of paradise", "Стрелиция"),
    ("monkshood", "Борец (аконит)"),
    ("globe thistle", "Мордовник"),
    ("snapdragon", "Львиный зев"),
    ("colt's foot", "Мать-и-мачеха"),
    ("king protea", "Протея королевская"),
    ("spear thistle", "Чертополох копьевидный"),
    ("yellow iris", "Ирис жёлтый"),
    ("globe-flower", "Купальница"),
    ("purple coneflower", "Эхинацея пурпурная"),
    ("peruvian lily", "Альстрёмерия"),
    ("balloon flower", "Платикодон"),
    ("giant white arum lily", "Белая калла"),
    ("fire lily", "Лилия огненная"),
    ("pincushion flower", "Скабиоза"),
    ("fritillary", "Рябчик"),
    ("red ginger", "Красный имбирь"),
    ("grape hyacinth", "Мускари"),
    ("corn poppy", "Мак полевой"),
    ("prince of wales feathers", "Целозия"),
    ("stemless gentian", "Горечавка бесстебельная"),
    ("artichoke", "Артишок"),
    ("sweet william", "Гвоздика бородатая"),
    ("carnation", "Гвоздика садовая"),
    ("garden phlox", "Флокс метельчатый"),
    ("love in the mist", "Нигелла"),
    ("mexican aster", "Космея"),
    ("alpine sea holly", "Синеголовник альпийский"),
    ("ruby-lipped cattleya", "Каттлея"),
    ("cape flower", "Капский цветок"),
    ("great masterwort", "Астранция крупная"),
    ("siam tulip", "Куркума (сиамский тюльпан)"),
    ("lenten rose", "Морозник"),
    ("barbeton daisy", "Гербера"),
    ("daffodil", "Нарцисс"),
    ("sword lily", "Гладиолус"),
    ("poinsettia", "Пуансеттия"),
    ("bolero deep blue", "Эустома (лизиантус)"),
    ("wallflower", "Желтофиоль"),
    ("marigold", "Бархатцы"),
    ("buttercup", "Лютик"),
    ("oxeye daisy", "Нивяник"),
    ("common dandelion", "Одуванчик"),
    ("petunia", "Петуния"),
    ("wild pansy", "Анютины глазки"),
    ("primula", "Примула"),
    ("sunflower", "Подсолнух"),
    ("pelargonium", "Пеларгония"),
    ("bishop of llandaff", "Георгин «Епископ Лландафский»"),
    ("gaura", "Гаура"),
    ("geranium", "Герань"),
    ("orange dahlia", "Георгин оранжевый"),
    ("pink-yellow dahlia", "Георгин розово-жёлтый"),
    ("cautleya spicata", "Каутлея колосовая"),
    ("japanese anemone", "Анемона японская"),
    ("black-eyed susan", "Рудбекия"),
    ("silverbush", "Вьюнок серебристый"),
    ("californian poppy", "Эшшольция калифорнийская"),
    ("osteospermum", "Остеоспермум"),
    ("spring crocus", "Крокус весенний"),
    ("bearded iris", "Ирис бородатый"),
    ("windflower", "Ветреница"),
    ("tree poppy", "Ромнея (древовидный мак)"),
    ("gazania", "Гацания"),
    ("azalea", "Азалия"),
    ("water lily", "Кувшинка"),
    ("rose", "Роза"),
    ("thorn apple", "Дурман"),
    ("morning glory", "Ипомея"),
    ("passion flower", "Страстоцвет"),
    ("lotus", "Лотос"),
    ("toad lily", "Трициртис"),
    ("anthurium", "Антуриум"),
    ("frangipani", "Плюмерия"),
    ("clematis", "Клематис"),
    ("hibiscus", "Гибискус"),
    ("columbine", "Аквилегия"),
    ("desert-rose", "Адениум"),
    ("tree mallow", "Лаватера"),
    ("magnolia", "Магнолия"),
    ("cyclamen", "Цикламен"),
    ("watercress", "Жеруха (кресс-салат)"),
    ("canna lily", "Канна"),
    ("hippeastrum", "Гиппеаструм"),
    ("bee balm", "Монарда"),
    ("ball moss", "Тилландсия"),
    ("foxglove", "Наперстянка"),
    ("bougainvillea", "Бугенвиллея"),
    ("camellia", "Камелия"),
    ("mallow", "Мальва"),
    ("mexican petunia", "Руэллия"),
    ("bromelia", "Бромелия"),
    ("blanket flower", "Гайлардия"),
    ("trumpet creeper", "Кампсис"),
    ("blackberry lily", "Белламканда"),
]

assert len(CLASSES) == 102
assert CLASSES[0][0] == "pink primrose" and CLASSES[73][0] == "rose"

path = Path(__file__).resolve().parent.parent / "shared" / "classes.json"
old = None
if path.exists():
    shutil.copy(path, path.with_suffix(".old.json"))
    old = json.loads(path.read_text(encoding="utf-8"))

data = [{"id": i, "label": en, "name_ru": ru} for i, (en, ru) in enumerate(CLASSES)]

if isinstance(old, dict):          # если файл - объект с обёрткой, сохраняем её
    for k, v in old.items():
        if isinstance(v, list):
            old[k] = data
            break
    result = old
else:
    result = data

path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print("written", len(data), "classes ->", path)