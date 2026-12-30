"""Camera lens, 10 elements, 100 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (0.0, 0.004553, 9.829e-08, 5.007e-11, -1.916e-14, 5.896e-18),
    13: (0.0, -0.004326, -2.413e-08, 6.084e-11, -2.496e-14, 4.423e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (209.22, 12.31, 1.816),  # 1
    (-4382.55, 0.29, None),
    (INF, 5.77, 1.51742),
    (71.72, 16.73, 1.816),
    (298.96, 2.28, None),  # 5
    (2797.06, 5.1, 1.51742),
    (51.87, 17.88, None),
    (INF, 17.88, None),
    (-51.11, 3.47, 1.80518),
    (125.0, 25.96, 1.816),  # 10
    (-71.44, 3.94, None),
    (-59.32, 4.81, 1.80518),
    (INF, 0.29, None),
    (-428.25, 14.42, 1.883),
    (-93.85, 0.19, None),  # 15
    (986.86, 10.77, 1.883),
    (-190.57, 0.96, None),
    (142.39, 8.94, 1.55963),
    (961.53, 75.07048, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4717245A/numerical-example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
