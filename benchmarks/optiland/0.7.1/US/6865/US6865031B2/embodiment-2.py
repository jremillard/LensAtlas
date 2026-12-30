"""Camera lens, 6 elements, 10 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4096, -0.00011475, 1.9874e-05, -2.1131e-06, 7.4768e-08),
    11: (-225.6, 0.00023035, -4.3102e-07, -9.076e-11, -3.3782e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.08, 1.27, 1.58313),  # 1
    (4.402, 0.89, None),
    (6.819, 2.16, 1.883),
    (24.087, 2.4, None),
    (INF, 2.21, None),  # 5
    (INF, 0.7, None),
    (-5.069, 0.7, 1.92286),
    (-22.578, 2.95, 1.883),
    (-6.26, 0.13, None),
    (11.375, 2.8, 1.6935),  # 10
    (-80.314, 2.53, None),
    (INF, 2.8, 1.51633),
    (INF, 5.426819, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865031B2/embodiment-2")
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
