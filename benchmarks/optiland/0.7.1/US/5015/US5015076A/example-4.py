"""Projection television lens, 7 lenses, F/1.2, f = 136.18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1249.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.331488, 8.39622e-08, 5.93244e-11, 3.13441e-15, 3.91019e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (182.866, 15.0, 1.72391),  # 1
    (-4414.347, 0.41, None),
    (96.423, 15.28, 1.69661),
    (289.896, 7.01, None),
    (-3000.0, 4.38, 1.73429),  # 5
    (79.552, 66.5, None),
    (117.37, 25.44, 1.60548),
    (-155.853, 1.06, None),
    (-166.538, 3.68, 1.62409),
    (-347.184, 25.92, None),  # 10
    (172.816, 29.58, 1.51825),
    (-521.651, 29.44, None),
    (-59.855, 5.32, 1.58975),
    (INF, 8.41, None),
    (INF, 16.13, 1.54212),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-4")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
