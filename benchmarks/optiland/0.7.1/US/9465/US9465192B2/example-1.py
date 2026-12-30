"""Camera lens, 7 elements, 18.3 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.6575, 7.7887e-05, -3.02515e-06, 1.8397e-07, -4.88835e-09),
    13: (-1.82416, 0.0001794, 5.52949e-06, 4.13662e-08, 8.00503e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (173.168, 0.8, 1.51633),  # 1
    (13.509, 1.93, None),
    (-21.711, 0.84, 1.64769),
    (INF, 0.1, None),
    (16.633, 0.8, 1.84666),  # 5
    (10.692, 2.26, 1.883),
    (-32.089, 1.51, None),
    (INF, 0.99, None),
    (14.742, 2.85, 1.883),
    (-8.6, 0.6, 1.68893),  # 10
    (12.507, 1.8, None),
    (-12.811, 1.2, 1.81),
    (-14.06, 10.23566, None),
    (INF, 1.5, 1.52301),
    (INF, 1.0, 1.54),  # 15
    (INF, 1.37, None),
    (INF, 0.7, 1.5377),
    (INF, 0.499995, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465192B2/example-1")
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
