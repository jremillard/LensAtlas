"""Wide-angle lens, 5 elements, 18.05 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.1551e-06, -8.9212e-09, -9.3665e-11, 1.6433e-13),
    8: (0.0, 0.00016904, 1.3085e-07, 2.0119e-09, 5.1169e-10),
    10: (0.0, 4.074e-05, -4.7577e-08, -1.1307e-09, 3.0944e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.8617, 5.059, 1.8044),  # 1
    (8.5912, 5.568, None),
    (21.3355, 2.5, 1.80518),
    (26.4212, 7.558, None),
    (INF, 0.36, None),  # 5
    (9.5251, 2.392, 1.80518),
    (6.1711, 3.975, 1.603),
    (-20.0405, 9.088, None),
    (-6.4386, 2.0, 1.497),
    (-14.0232, 7.062665, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-4")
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
