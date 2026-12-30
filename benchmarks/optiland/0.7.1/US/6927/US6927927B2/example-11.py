"""Miniature camera lens, 3 elements, 3.467 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.01505, 0.0017624, -0.00028942, 0.00015435),
    2: (0.0, 0.12063, 0.053318, -0.034519, 0.1536),
    4: (0.0, 0.021812, 0.013669, 0.0089058, -0.010085),
    5: (-0.89031, 0.13179, -0.087983, 0.039597, -0.0051378),
    6: (0.0, -0.098804, 0.025381, -0.0041254, -0.00074291),
    7: (-6.0, -0.069548, 0.027279, -0.0076305, 0.00073965),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.914, 1.633, 1.5834),  # 1
    (2.253, 0.545, None),
    (INF, 0.3, None),
    (5.484, 2.097, 1.53048),
    (-0.992, 0.1, None),  # 5
    (6.928, 0.7, 1.5834),
    (1.261, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.702295, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-11")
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
