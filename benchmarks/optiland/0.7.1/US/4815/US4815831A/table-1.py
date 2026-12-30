"""Projection television lens corrected for color, with 5 lenses, f = 102.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.33, 1.14e-07, -1.96e-11, 4.67e-15, -3.89e-19),
    4: (-0.01, 3.68e-07, 7.36e-11, -1.95e-14, 2.51e-18),
    7: (0.01, -1.32e-07, -2.86e-11, -4.22e-15, -9.02e-19),
    9: (0.01, -4.16e-06, 2.49e-09, -6.84e-13, 8.21e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.104, 1.491),  # 1
    (-451.3, 122.0, None),
    (68.335, 23.923, 1.491),
    (-971.62, 2.115, None),
    (-3992.24, 7.0, 1.589),  # 5
    (139.816, 0.411, None),
    (95.792, 20.0, 1.491),
    (-163.414, 55.594, None),
    (-48.628, 2.0, 1.491),
    (INF, 2.053275, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-1")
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
