"""Projection television lens, 7 lenses, F/1.2, f = 136.04 mm. Optiland 0.7.1.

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
DISTANCE = 1256.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.316, -8.83784e-09, -2.4081e-13, -2.3639e-18, -1.09501e-21),
    11: (0.0, -4.90017e-07, -1.00924e-10, -2.63563e-15, -8.40265e-18),
    12: (0.0, -6.19209e-08, 1.21883e-11, -3.59893e-15, 8.93348e-18),
    13: (-0.663848, 2.84077e-07, -5.70865e-11, 6.52601e-14, -1.3889e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (189.391, 13.0, 1.72391),  # 1
    (-8102.491, 2.2, None),
    (80.81, 15.28, 1.69661),
    (180.905, 7.01, None),
    (1321.456, 4.38, 1.73429),  # 5
    (73.787, 49.91, None),
    (95.211, 27.0, 1.60548),
    (-176.262, 7.86, None),
    (-170.556, 3.5, 1.58975),
    (-615.824, 35.97, None),  # 10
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
    lens = Optic("US5015076A/example-5")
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
