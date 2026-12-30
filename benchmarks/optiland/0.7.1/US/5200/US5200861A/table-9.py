"""Wide-angle projection lens with even light, 31.8 mm, F/2. Optiland 0.7.1.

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
DISTANCE = 1104.977  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.5049e-05, -6.0329e-07, 7.1036e-09, 7.394e-11, -1.4417e-12, 7.115e-15),
    2: (0.0, 0.00011952, 6.5573e-07, -2.3267e-08, 1.5254e-09, -3.1105e-11, 2.5483e-13),
    4: (0.0, -0.00011952, -6.5573e-07, 2.3267e-08, -1.5254e-09, 3.1105e-11, -2.5483e-13),
    5: (0.0, -9.5049e-05, 6.0329e-07, -7.1036e-09, -7.394e-11, 1.4417e-12, -7.115e-15),
    9: (0.0, -8.2733e-06, 2.0516e-09, 1.3076e-11, -3.2641e-14, 2.7708e-17, -5.6395e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.3688, 7.0, 1.49354),  # 1
    (19.2931, 3.17, None),
    (INF, 3.219, None),
    (-19.2931, 7.0, 1.49354),
    (-22.3688, 4.2083, None),  # 5
    (-30.6876, 2.0, 1.73432),
    (41.8645, 16.0, 1.59142),
    (-22.491, 0.2, None),
    (43.4151, 15.0, 1.49354),
    (-54.7325, 36.3263, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-9")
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
