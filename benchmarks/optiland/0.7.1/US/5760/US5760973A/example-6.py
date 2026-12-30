"""Camera lens, 8 elements, 28.2 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (1.6126, -0.00017912, -5.1823e-07, -3.9278e-08, 5.1059e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-14.593, 1.0, 1.63665),  # 1
    (215.917, 0.05, None),
    (15.427, 3.14, 1.834),
    (-12.377, 0.8, 1.83812),
    (-29.227, 1.0, None),  # 5
    (INF, 2.84, None),
    (-9.704, 0.9, 1.55978),
    (-19.329, 0.05, None),
    (30.9, 4.45, 1.834),
    (-7.417, 0.8, 1.72008),  # 10
    (-66.298, 2.33, None),
    (-12.454, 0.1, 1.5194),
    (-10.71, 0.9, 1.5168),
    (-66.219, 17.158935, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-6")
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
