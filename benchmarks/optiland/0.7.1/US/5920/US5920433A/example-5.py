"""Camera lens, 9 elements, 21.86 mm, f/1.35. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0595, 2.73919e-06, -5.58766e-10, 4.81445e-13),
    14: (-0.410766, -3.88384e-06, 7.61938e-10, -4.40278e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (85.441, 3.2, 1.49171),  # 1
    (29.261, 21.27, None),
    (67.896, 2.0, 1.60311),
    (24.641, 21.56, None),
    (55.696, 4.67, 1.84666),  # 5
    (225.731, 15.35, None),
    (-270.587, 5.27, 1.834),
    (-45.202, 11.75, None),
    (-28.818, 2.5, 1.84666),
    (53.053, 15.62, 1.6968),  # 10
    (-40.035, 0.25, None),
    (47.476, 15.72, 1.60311),
    (-189.244, 17.93, None),
    (45.871, 9.0, 1.49171),
    (-81.095, 3.81, None),  # 15
    (-38.326, 2.5, 1.51633),
    (-250.55, 13.608595, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5920433A/example-5")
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
