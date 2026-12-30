"""Camera lens, 6 elements, 5 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-19.3134, -0.00610087, 0.00092091, -6.7486e-05, -5.63505e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.406, 0.6, 1.51633),  # 1
    (2.866, 4.5, None),
    (5.898, 1.7, 1.6968),
    (-6.979, 1.34, None),
    (INF, 1.71, None),  # 5
    (-3.03, 0.6, 1.84666),
    (10.297, 0.16, None),
    (-867.093, 2.2, 1.804),
    (-4.268, 0.2, None),
    (9.319, 2.2, 1.7725),  # 10
    (-21.805, 1.75, None),
    (INF, 2.2, 1.51633),
    (INF, 1.002382, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6833967B2/embodiment-1")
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
