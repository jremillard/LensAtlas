"""Wide-angle projection lens with even light, 48.2 mm, F/3. Optiland 0.7.1.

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
DISTANCE = 1013.898  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.1254e-05, 5.6903e-08, -6.2128e-10, 4.5344e-12, -1.4394e-14, 2.026e-17),
    2: (0.0, 2.0543e-05, 1.8301e-07, -1.1631e-09, 5.8893e-12, 3.9371e-15, 2.7849e-17),
    4: (0.0, -2.0543e-05, -1.8301e-07, 1.1631e-09, -5.8893e-12, -3.9371e-15, -2.7849e-17),
    5: (0.0, -2.1254e-05, -5.6903e-08, 6.2128e-10, -4.5344e-12, 1.4394e-14, -2.026e-17),
    13: (0.0, -2.5664e-06, 2.2422e-10, -1.2244e-13, 1.0463e-17, 1.8431e-20, -4.265e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (32.8015, 5.5, 1.49378),  # 1
    (18.8153, 11.98, None),
    (INF, 11.1499, None),
    (-18.8153, 5.5, 1.49378),
    (-32.8015, 0.2, None),  # 5
    (-185.2716, 13.0, 1.51872),
    (-32.2108, 14.885, None),
    (237.7289, 27.0, 1.51872),
    (-40.1654, 3.5, 1.81264),
    (-150.1598, 0.2, None),  # 10
    (77.1191, 21.0, 1.51872),
    (INF, 0.2, None),
    (74.9029, 12.0, 1.49378),
    (-500.0, 52.5522, None),
    (INF, 7.5, 1.52458),  # 15
    (INF, 0.0071, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-3")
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
