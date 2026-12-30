"""Projection television lens, 7 lenses, F/1.2, f = 136.06 mm. Optiland 0.7.1.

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
DISTANCE = 1255.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.79682e-07, -1.00774e-10, -2.63511e-15, -8.40265e-18),
    12: (0.0, -6.26348e-08, 1.21598e-11, -3.59835e-15, 8.93349e-18),
    13: (-0.663848, 2.91461e-07, -5.70343e-11, 6.52599e-14, -1.3889e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (188.804, 13.0, 1.72391),  # 1
    (-16170.78, 2.2, None),
    (80.81, 15.28, 1.69661),
    (180.905, 7.01, None),
    (1321.456, 4.38, 1.73429),  # 5
    (73.787, 49.91, None),
    (95.025, 27.0, 1.60548),
    (-170.859, 7.86, None),
    (-158.489, 3.5, 1.58975),
    (-519.291, 35.97, None),  # 10
    (370.742, 5.0, 1.4941),
    (-326.152, 30.46, None),
    (-60.847, 3.5, 1.58975),
    (-90.0, 15.99, 1.41),
    (INF, 7.0, 1.54212),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-1")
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
