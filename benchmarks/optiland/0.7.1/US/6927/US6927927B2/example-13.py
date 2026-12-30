"""Miniature camera lens, 3 elements, 3.507 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (50.0, 0.0056767, 0.0035339, -0.001679, 0.00018541),
    2: (14.652, 0.029585, 0.0049258, -0.006837, 0.0021683),
    4: (0.4877, -0.07914, -0.047628, 0.048397, -0.11082),
    5: (-2.0, -0.010074, -0.10146, 0.069391, -0.022979),
    6: (1.1028, -0.038111, 0.0040875, 0.002779, -0.0024091),
    7: (-7.0, -0.045478, 0.020696, -0.0067145, 0.00063538),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.391, 0.872, 1.53048),  # 1
    (-6.304, 0.938, None),
    (INF, 0.5, None),
    (-3.703, 1.649, 1.53048),
    (-0.852, 0.1, None),  # 5
    (11.946, 0.7, 1.5834),
    (1.225, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.7531624, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-13")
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
