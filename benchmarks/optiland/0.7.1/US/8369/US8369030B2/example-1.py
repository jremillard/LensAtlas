"""Camera lens, 8 elements, 6.02 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.45, -0.000325734, -9.32912e-06, 7.29745e-08, -6.48034e-09),
    14: (0.0, -0.000292559, 2.21131e-06, -1.61322e-07, 2.26618e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.698, 1.2, 1.497),  # 1
    (8.1, 2.22, None),
    (17.5, 1.2, 1.51633),
    (5.063, 9.6, None),
    (18.344, 1.71, 1.83481),  # 5
    (-85.084, 6.68, None),
    (INF, 3.5, None),
    (INF, 2.27, 1.497),
    (-7.572, 1.0, 1.72151),
    (-20.507, 0.2, None),  # 10
    (12.858, 1.0, 1.65412),
    (8.287, 3.03, 1.497),
    (-26.318, 3.75, None),
    (17.173, 1.5, 1.51633),
    (107.573, 6.38, None),  # 15
    (INF, 1.5, 1.5),
    (INF, 0.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-1")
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
