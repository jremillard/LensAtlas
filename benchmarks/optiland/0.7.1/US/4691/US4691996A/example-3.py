"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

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
    5: (0.0, -2.206e-06, 0.0, 0.0, 0.0),
    9: (-0.34, 7.905e-07, -3.253e-08, 1.243e-10, -2.831e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.793, 8.75, 1.7725),  # 1
    (94.172, 2.64, None),
    (-162.799, 1.76, 1.84666),
    (77.424, 5.21, None),
    (120.247, 4.06, 1.49176),  # 5
    (-471.604, 0.59, None),
    (1237.545, 4.45, 1.60342),
    (-72.368, 27.58, None),
    (-16.96, 4.4, 1.49176),
    (-29.27, 34.42003, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4691996A/example-3")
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
