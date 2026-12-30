"""Zoom lens, 10 elements, 3.647 to 51.317 mm, f/1.856 to 2.996. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 14.98, 7.99, 1.01, 3.975385),
    2: (11.258, 4.322, 1.958, 7.042, 3.977391),
    3: (13.722, 1.858, 6.114, 2.886, 3.975743),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.4604, -0.000308974, 1.31629e-06),
    16: (-0.257376, -9.44773e-05, 2.49141e-06),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (35.088, 0.7, 1.80518),  # 1
        (15.861, 4.2, 1.60311),
        (-169.488, 0.15, None),
        (14.758, 2.45, 1.6968),
        (46.48, d5, None),  # 5
        (48.342, 0.5, 1.806),
        (3.931, 2.02, None),
        (-6.559, 0.55, 1.66547),
        (4.179, 1.9, 1.80518),
        (-450.0, d10, None),  # 10
        (9.022, 2.8, 1.5145),
        (-11.574, 2.09, None),
        (-14.5, 0.8, 1.7552),
        (9.153, 3.3, 1.53358),
        (-9.134, d15, None),  # 15
        (9.8, 1.8, 1.5145),
        (211.668, d17, None),
        (INF, 2.6, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6542312B1/example-5")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_group3"] = focal_length(build(table[10:15], first=11))
out["f_group4"] = focal_length(build(table[15:17], first=16))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
