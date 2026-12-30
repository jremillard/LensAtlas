"""Camera lens, 9 elements, 6 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.40687, -0.000360864, -2.38402e-05, 6.28983e-07, -2.42525e-08),
    16: (0.0, -0.000401894, 3.25574e-06, -2.4148e-07, 3.20689e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.683, 1.2, 1.48749),  # 1
    (7.43, 2.64, None),
    (16.0, 1.2, 1.51633),
    (4.763, 3.85, None),
    (25.619, 1.42, 1.83481),  # 5
    (127.934, 8.75, None),
    (32.911, 1.59, 1.66672),
    (-23.844, 0.7, None),
    (INF, 5.16, None),
    (13.187, 2.36, 1.497),  # 10
    (-10.11, 1.0, 1.72047),
    (-19.398, 0.5, None),
    (30.091, 1.65, 1.7552),
    (8.0, 1.49, 1.497),
    (15.165, 1.2, None),  # 15
    (13.879, 2.0, 1.51633),
    (-31.006, 6.96, None),
    (INF, 1.24, 1.5168),
    (INF, 0.599798, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8018663B2/example-4")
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
