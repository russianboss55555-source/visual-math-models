# Visual Math Models

Проект демонстрирует визуализацию математических моделей средствами Python, NumPy и Matplotlib.

## Состав

- `main.py` — запуск программы;
- `models.py` — вычисление математических моделей;
- `visualization.py` — построение и сохранение графиков;
- `requirements.txt` — список зависимостей;
- `results/` — сохранённые изображения визуализации.

## Модели

1. Затухающее колебание:

```text
y(t) = A * exp(-b*t) * cos(w*t)
```

2. Трёхмерная поверхность:

```text
z(x, y) = sin(x) * cos(y)
```

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

После запуска в каталоге `results/` будут созданы изображения:

- `damped_oscillation_2d.png` — основной 2D-график затухающего колебания;
- `surface_3d.png` — основная 3D-поверхность;
- `damped_oscillation_check.png` — контрольный график затухающего колебания с огибающими;
- `surface_3d_check.png` — контрольная визуализация 3D-поверхности.
