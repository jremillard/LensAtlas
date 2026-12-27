"""US11892599B2/embodiment-2: miniature camera lens, 9 elements, 8.473 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.473 / 1.9
HALF_FIELD = 36.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.688, None),  # 1: stop
    (3.907, 0.689, (1.544, 55.9)),
    (6.607, 0.268, None),
    (6.425, 0.28, (1.639, 23.5)),
    (3.595, 0.175, None),  # 5
    (4.423, 1.286, (1.544, 55.9)),
    (60.668, 0.144, None),
    (39.442, 0.592, (1.544, 55.9)),
    (-24.922, 1.555, None),
    (-64.661, 1.204, (1.544, 55.9)),  # 10
    (-10.719, 0.226, None),
    (-8.576, 0.739, (1.639, 23.5)),
    (-15.107, 0.06, None),
    (36.001, 0.718, (1.544, 55.9)),
    (-19.054, 0.05, None),  # 15
    (-17.907, 0.422, (1.544, 55.9)),
    (-12.787, 0.579, None),
    (-22.9, 0.517, (1.535, 55.7)),
    (3.333, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.432, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30568, 1.0409e-03, -3.1661e-04, 1.8621e-04, -1.4902e-04, 8.6421e-05, -3.0586e-05, 6.2614e-06, -6.7896e-07, 3.0562e-08),
    3: (-4.7268, 3.8354e-03, -1.1761e-03, 4.9521e-04, -3.4081e-04, 1.7497e-04, -5.6227e-05, 1.1044e-05, -1.1816e-06, 5.2877e-08),
    4: (-17.009, -3.4904e-03, 2.8673e-03, -3.3861e-03, 2.3037e-03, -9.2269e-04, 2.2568e-04, -3.2855e-05, 2.6054e-06, -8.6678e-08),
    5: (-9.2989, 7.4629e-03, -1.5908e-03, -8.9954e-04, 1.2862e-03, -6.2516e-04, 1.6874e-04, -2.6433e-05, 2.2389e-06, -7.9514e-08),
    6: (-5.8883, 1.0138e-03, 6.6338e-04, -5.8172e-04, 1.4257e-04, 1.9263e-05, -2.084e-05, 5.0885e-06, -5.4789e-07, 2.294e-08),
    7: (-239.29, -1.7052e-02, 4.3044e-03, -3.2281e-03, 1.7963e-03, -6.1416e-04, 1.3023e-04, -1.6636e-05, 1.1761e-06, -3.5192e-08),
    8: (-417.12, -2.1034e-02, 4.2775e-03, -2.7407e-03, 1.5316e-03, -4.9458e-04, 9.751e-05, -1.1488e-05, 7.4298e-07, -2.0356e-08),
    9: (-38.918, -1.0105e-02, 6.4672e-04, -6.5072e-05, -5.8642e-05, 5.2017e-05, -1.7012e-05, 2.7651e-06, -2.273e-07, 7.6108e-09),
    10: (555.05, -4.9739e-03, -5.1975e-04, -7.2847e-04, 4.1946e-04, -1.4341e-04, 3.0303e-05, -4.0249e-06, 3.0745e-07, -9.9608e-09),
    11: (-72.069, -8.1569e-03, -3.1605e-07, -1.0753e-03, 4.6053e-04, -8.8631e-05, 9.0923e-06, -5.1341e-07, 1.5861e-08, -2.3518e-10),
    12: (5.2441, -8.3546e-03, 3.0397e-03, -1.8372e-03, 6.2023e-04, -1.1306e-04, 1.1922e-05, -7.4729e-07, 2.677e-08, -4.8192e-10),
    13: (1.0388, -1.0976e-02, 2.8539e-03, -8.5092e-04, 1.4736e-04, -1.296e-05, 5.3842e-07, -9.2637e-09, 1.6341e-10, -6.0907e-12),
    14: (38.563, 6.2346e-03, -3.5644e-03, 4.2711e-04, -9.786e-05, 2.2103e-05, -2.7417e-06, 1.8782e-07, -6.8485e-09, 1.0477e-10),
    15: (-47.016, 2.2686e-02, -6.0091e-03, 7.0616e-04, -4.7595e-05, 1.9882e-06, -5.3172e-08, 9.5526e-10, -1.2391e-11, 9.2723e-14),
    16: (-39.809, 2.2698e-02, -6.0083e-03, 7.0622e-04, -4.7595e-05, 1.9881e-06, -5.3181e-08, 9.5495e-10, -1.2383e-11, 9.5337e-14),
    17: (-108.39, 2.2845e-02, -6.0102e-03, 7.0606e-04, -4.7599e-05, 1.988e-06, -5.318e-08, 9.5498e-10, -1.2394e-11, 9.3738e-14),
    18: (-3.9102, -1.2206e-02, 7.2305e-04, 8.4176e-05, -1.4236e-05, 1.0064e-06, -4.4204e-08, 1.2629e-09, -2.1456e-11, 1.6199e-13),
    19: (-8.89, -1.1105e-02, 1.2811e-03, -8.918e-05, 4.2586e-06, -1.6013e-07, 5.0352e-09, -1.1921e-10, 1.7379e-12, -1.1212e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11892599B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
