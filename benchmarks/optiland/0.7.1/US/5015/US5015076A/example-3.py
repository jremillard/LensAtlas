"""Projection television lens, 7 lenses, F/1.2, f = 136.16 mm. Optiland 0.7.1.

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
DISTANCE = 1262.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.59649e-07, -5.16003e-11, -6.27843e-15, -4.04854e-18),
    13: (-0.26266, -1.8212e-07, 3.40875e-11, 2.79964e-14, -1.46647e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (180.332, 15.0, 1.72391),  # 1
    (879.973, 0.3, None),
    (89.312, 15.28, 1.69661),
    (284.319, 7.01, None),
    (-5553.78, 4.38, 1.73429),  # 5
    (78.754, 48.87, None),
    (95.133, 27.63, 1.60548),
    (-187.531, 7.13, None),
    (-177.907, 3.5, 1.62409),
    (-369.324, 24.75, None),  # 10
    (595.202, 30.0, 1.4941),
    (-243.032, 28.48, None),
    (-70.293, 3.5, 1.58975),
    (INF, 8.41, None),
    (INF, 16.62, 1.54212),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-3")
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
