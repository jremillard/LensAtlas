"""Camera lens, 6 elements, 5.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0011561, 9.1825e-06, 1.927e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.348, 1.2, 1.6691),  # 1
    (2.85, 1.55, None),
    (8.313, 2.87, 1.84666),
    (12.653, 1.35, None),
    (INF, 3.08, None),  # 5
    (-16.615, 3.72, 1.741),
    (-6.296, 0.1, None),
    (20.755, 3.68, 1.56384),
    (-6.336, 1.2, 1.84666),
    (-23.152, 0.2, None),  # 10
    (10.991, 2.41, 1.6968),
    (49.036, 3.77, None),
    (INF, 5.0, 1.51633),
    (INF, -0.004071144, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999337A/embodiment-5")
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
