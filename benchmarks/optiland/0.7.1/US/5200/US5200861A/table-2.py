"""Wide-angle projection lens with even light, 49.2 mm, F/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1037.051  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.1438e-06, 6.6971e-08, 6.6016e-10, 4.6032e-12, -1.49e-14, 1.88e-17),
    2: (0.0, 2.4632e-06, 3.4507e-07, -2.4588e-09, 3.0071e-12, 8.6228e-14, -3.6929e-16),
    4: (0.0, -2.5177e-05, -1.8804e-07, 2.9206e-10, -6.4143e-13, -3.6155e-14, 1.0792e-16),
    5: (0.0, -1.1031e-05, -6.7063e-08, 5.4704e-10, 4.6228e-12, 1.6128e-14, -2.5696e-17),
    11: (0.0, -1.0937e-06, -8.8407e-10, 3.7569e-13, 2.5503e-16, -4.8636e-20, -5.8071e-24),
    12: (0.0, 1.4726e-06, -2.1298e-09, 5.1792e-13, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (28.7823, 8.0, 1.49354),  # 1
    (15.3391, 8.5, None),
    (INF, 8.2622, None),
    (-19.2783, 8.0, 1.49354),
    (-22.0151, 0.7006, None),  # 5
    (-278.3887, 12.0, 1.79014),
    (-36.102, 5.678, None),
    (-219.4608, 3.0, 1.81264),
    (41.9952, 32.8145, 1.59142),
    (-70.2855, 37.5903, None),  # 10
    (48.8208, 16.815, 1.49354),
    (145.94, 21.3026, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
