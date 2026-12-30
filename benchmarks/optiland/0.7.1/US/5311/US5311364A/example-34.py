"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00196, -1.46168e-07, 8.63897e-10, 1.33465e-12, -2.86779e-14),
    6: (0.00228, -3.2601e-06, 2.31558e-08, -4.11491e-10, -1.0453e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.063, 7.061, 1.816),  # 1
    (102.103, 2.196, 1.84666),
    (34.789, 0.308, None),
    (13.36, 2.33, 1.84666),
    (9.901, 10.181, None),  # 5
    (-8.684, 1.911, 1.84666),
    (-11.103, 0.386, None),
    (-85.916, 2.237, 1.84666),
    (174.694, 5.599, 1.816),
    (-20.432, 27.457, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.141756, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-34")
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
