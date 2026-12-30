"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -2.8392e-06, 1.4749e-09, -7.0625e-12, 1.1544e-14, -6.8879e-18),
    9: (0.0, 1.9318e-07, -3.008e-10, 1.245e-11, -2.2167e-14, 1.8472e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (42.742, 10.98, 1.60311),  # 1
    (109.55, 3.9, None),
    (514.917, 4.5, 1.4914),
    (244.125, 3.78, None),
    (-207.479, 4.5, 1.84666),  # 5
    (90.997, 6.02, None),
    (88.59, 13.17, 1.7885),
    (-70.517, 33.24, None),
    (-29.196, 5.05, 1.4914),
    (-71.775, 29.95409, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-11")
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
