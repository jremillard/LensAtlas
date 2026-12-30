"""Miniature camera lens, 5 elements, 2.555 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.54255, -0.021033, -0.079912, 0.21524, -0.050824, -1.041, 0.65694, 0.40672),
    2: (-13.044, 0.11591, 0.05302, -0.5769, 0.26129, 0.0, 0.0, 0.0),
    4: (-73.607, 0.025467, 0.612, -2.1788, 2.0538, -0.26718, 0.0, 0.0),
    5: (-7.0628, 0.033995, 0.50809, -1.2817, 0.50965, 1.523, -2.0862, 0.72356),
    6: (-70.494, -0.1505, 0.13562, -0.058089, 0.23831, 0.53146, -0.50504, -0.078466),
    7: (23.069, -0.13394, 0.0093223, -0.16912, 0.19707, 0.38709, -0.48903, 0.55613),
    8: (0.0, 0.004748, -0.0049994, 0.069145, -0.14701, -0.0048372, 0.068039, -0.013239),
    9: (-3.7978, -0.17158, 0.29052, -0.15408, 0.0051273, 0.021992, -0.0018385, -0.0029307),
    10: (90.0, -0.13109, 0.03352, 0.0030882, -0.0012914, -6.1803e-05, 6.41e-05, -1.8627e-05),
    11: (-6.1992, -0.11826, 0.049462, -0.017089, 0.0027101, -0.00013841, -3.7874e-06, 5.82e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6796, 0.3405, 1.544),  # 1
    (-4.1385, 0.02, None),
    (INF, 0.0199, None),
    (2.8044, 0.2, 1.636),
    (1.1158, 0.2821, None),  # 5
    (6.1565, 0.3205, 1.544),
    (-7.4985, 0.445, None),
    (-2.8115, 0.4753, 1.544),
    (-0.7672, 0.2695, None),
    (24.9216, 0.297, 1.582),  # 10
    (0.8717, 0.3985, None),
    (INF, 0.175, 1.517),
    (INF, 0.2566, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9927595B2/embodiment-4")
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
