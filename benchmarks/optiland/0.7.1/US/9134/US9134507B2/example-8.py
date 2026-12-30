"""Camera lens, 7 elements, 18.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.31354, 4.3906e-05, -1.54647e-06, 9.94796e-08, -1.38635e-09),
    13: (-2.16285, 0.000275665, 4.58115e-06, 1.02845e-07, -1.35694e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (50.0, 0.8, 1.51633),  # 1
    (11.239, 2.03, None),
    (-17.41, 0.6, 1.6727),
    (INF, 0.2, None),
    (12.482, 2.3, 1.7725),  # 5
    (-33.848, 1.51, None),
    (INF, 1.0, None),
    (13.642, 2.82, 1.883),
    (-8.732, 0.6, 1.69895),
    (16.067, 1.85, None),  # 10
    (-8.748, 0.8, 1.64769),
    (-37.243, 1.2, 1.8208),
    (-13.097, 12.72, None),
    (INF, 1.4, 1.5168),
    (INF, 0.500144, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9134507B2/example-8")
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
