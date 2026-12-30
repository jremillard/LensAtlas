"""Camera lens, 6 elements, 6.234 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.288604, -0.0010381, -4.7442e-05, -3.32298e-05, 9.04682e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.425, 0.6, 1.60311),  # 1
    (3.146, 4.53, None),
    (4.12, 1.76, 1.49171),
    (-5.799, 1.26, None),
    (INF, 2.03, None),  # 5
    (-2.441, 0.6, 1.84666),
    (22.473, 0.17, None),
    (-21.746, 2.2, 1.7725),
    (-4.065, 0.2, None),
    (10.759, 2.2, 1.7725),  # 10
    (-16.659, 3.26, None),
    (INF, 2.2, 1.51633),
    (INF, 1.002084, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833967B2/embodiment-4")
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
