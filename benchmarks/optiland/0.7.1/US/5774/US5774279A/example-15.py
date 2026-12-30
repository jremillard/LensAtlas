"""Camera lens, 7 elements, 3.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00138244, -0.000104222, 7.36781e-06, -2.16626e-07),
    6: (0.0, 0.00120923, 4.38173e-05, -4.16684e-07, 0.0),
    13: (0.0, 0.00313264, 3.62625e-05, 1.04597e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.448, 1.2, 1.492),  # 1
    (6.258, 2.5, None),
    (INF, 1.7, 1.492),
    (INF, 1.0, None),
    (-5.187, 2.0, 1.583),  # 5
    (-4.11, 2.0, None),
    (INF, 2.0, None),
    (4.34, 2.4, 1.48749),
    (-7.738, 0.5, None),
    (-5.383, 1.2, 1.583),  # 10
    (4.082, 0.3, None),
    (5.054, 2.6, 1.492),
    (-4.211, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 4.233322, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-15")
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
