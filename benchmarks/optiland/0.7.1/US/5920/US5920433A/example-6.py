"""Camera lens, 9 elements, 21.7 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (1.49476, 2.33769e-06, -7.44088e-10, 5.77423e-13),
    14: (-1.6047, -1.82688e-06, 2.13164e-10, -2.75644e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.844, 3.2, 1.49171),  # 1
    (29.088, 21.3, None),
    (58.534, 2.0, 1.60311),
    (24.639, 22.55, None),
    (59.014, 3.87, 1.84666),  # 5
    (187.002, 18.14, None),
    (-282.406, 4.81, 1.834),
    (-45.582, 12.42, None),
    (-27.721, 2.5, 1.84666),
    (63.534, 14.29, 1.6968),  # 10
    (-36.486, 0.7, None),
    (47.441, 14.28, 1.60311),
    (-184.453, 17.5, None),
    (47.738, 9.53, 1.49171),
    (-82.383, 3.96, None),  # 15
    (-38.379, 2.5, 1.51633),
    (-55191.055, 13.24035, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-6")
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
