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
    2: (-0.43185, -0.00011914, 2.0002e-05, -2.1183e-06, 7.5014e-08),
    11: (-225.62, 0.00029035, -6.129e-07, 1.8758e-09, -3.0797e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.284, 1.27, 1.58313),  # 1
    (4.684, 0.78, None),
    (7.251, 2.28, 1.883),
    (51.396, 2.27, None),
    (INF, 2.22, None),  # 5
    (INF, 0.68, None),
    (-4.991, 0.7, 1.92286),
    (-14.303, 3.08, 1.7725),
    (-5.84, 0.13, None),
    (11.084, 2.65, 1.6935),  # 10
    (-138.751, 2.53, None),
    (INF, 2.8, 1.51633),
    (INF, 5.881989, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6865031B2/embodiment-5")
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
