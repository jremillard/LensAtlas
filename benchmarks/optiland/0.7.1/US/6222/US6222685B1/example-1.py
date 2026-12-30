"""Camera lens, 5 elements, 6.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00031247, -3.557808e-07, 4.936034e-08, 1.923878e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.8252, 2.25011, 1.713),  # 1
    (4.2007, 3.3, None),
    (12.3876, 1.7823, 1.84666),
    (-499.848, 5.51732, None),
    (-21.5487, 0.91253, 1.84666),  # 5
    (7.0933, 2.80444, 1.6968),
    (-7.9424, 0.20161, None),
    (15.1686, 2.00543, 1.835),
    (-42.4969, 3.0, None),
    (INF, 4.328, 1.51633),  # 10
    (INF, 3.91017, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222685B1/example-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
