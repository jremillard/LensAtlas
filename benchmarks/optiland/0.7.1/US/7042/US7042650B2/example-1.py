"""Zoom lens, 6 elements, 6 to 17.3 mm, f/2.95 to 3.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.3  # no value depends on it

POSITIONS = {  # d2, d7, d9, d15
    1: (24.034, 2.226, 3.541, 0.9992591),
    2: (8.365, 6.979, 6.756, 0.9992778),
    3: (2.022, 7.757, 10.687, 0.9991803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0007458, 3.4138e-05, -5.0023e-07, 2.808e-09),
    2: (0.0, -0.00097039, 2.8781e-05, 4.3747e-07, -1.4397e-08),
    7: (0.0, 0.00085555, 3.5264e-05, -2.4596e-06, 1.5775e-07),
    12: (0.0, 3.2648e-05, -9.5567e-05, 3.523e-06, -2.5253e-07),
    13: (0.0, 0.0021988, -0.00022925, 1.1804e-05, -4.8219e-07),
}  # fmt: skip


def rows(d2, d7, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-60.355, 1.2, 1.5251),  # 1
        (9.499, d2, None),
        (INF, 1.0, None),
        (7.102, 2.62, 1.73713),
        (-15.425, 0.65, None),  # 5
        (-10.502, 0.8, 1.5834),
        (8.528, d7, None),
        (19.538, 2.405, 1.82498),
        (-25.473, d9, None),
        (-91.207, 0.8, 1.84666),  # 10
        (5.726, 0.1, None),
        (5.594, 3.625, 1.5251),
        (-10.505, 1.0, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042650B2/example-1")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
