"""Projection lens, 9 elements, 20.09 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (17.041178, 5.91051e-06, -4.87677e-09, 3.02565e-12, -3.40027e-16),
    2: (0.986328, 6.21784e-06, -9.17537e-09, 9.3619e-12, -3.2204e-15),
    17: (-29.95162, 6.65213e-06, -1.90228e-08, -9.91913e-12, 1.83491e-14),
    18: (30.0, 8.99955e-06, -1.29477e-08, -1.00556e-11, 1.85599e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (164.02814, 7.0, 1.49091),  # 1
    (139.13222, 0.3, None),
    (81.27125, 2.0, 1.6968),
    (33.51374, 7.13, None),
    (76.74242, 2.0, 1.61293),  # 5
    (46.43924, 1.53, None),
    (59.69807, 2.0, 1.63854),
    (35.34112, 55.0, None),
    (42.28191, 4.0, 1.69894),
    (-498.63001, 2.15, None),  # 10
    (INF, 26.03, None),
    (-30.0967, 3.01, 1.78472),
    (32.81563, 12.45, 1.6968),
    (-59.44211, 0.5, None),
    (47.9845, 15.0, 1.63854),  # 15
    (-69.20724, 0.3, None),
    (88.27549, 2.78, 1.49091),
    (643.08057, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.140723, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-8")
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
