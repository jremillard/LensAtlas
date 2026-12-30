"""Projection lens for a television tube, 56.5 mm, F/1.4. Optiland 0.7.1.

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
    2: (1.326, 8.05e-07, -1.55e-10, 2.12e-13, -1.48e-17),
    4: (0.01, 2.02e-06, 1.52e-09, -9.2e-13, 1.04e-15),
    6: (-0.01, 5.58e-07, 2.03e-12, -2.37e-13, 1.67e-17),
    7: (0.01, -1.91e-05, 3.69e-08, -1.74e-11, -9.76e-15),
    8: (0.01, -1.17e-05, 1.76e-08, -1.18e-11, 2.82e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (108.183, 7.287, 1.491),  # 1
    (336.795, 62.0, None),
    (39.019, 9.631, 1.491),
    (87.6, 1.379, None),
    (82.01, 10.327, 1.491),  # 5
    (-89.817, 39.714, None),
    (-27.17, 2.0, 1.491),
    (410.441, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-15")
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
