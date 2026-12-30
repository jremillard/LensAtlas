"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.4 to 8.3. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (7.93, 9.219706),
    2: (4.97, 20.695174),
    3: (2.93, 35.599623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.00010627284, 2.0889839e-06, -7.8624126e-08, 1.9229557e-09),
    10: (0.0, 5.7738292e-05, 1.2299472e-06, -7.9635417e-09, 0.0),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.532, 1.85, 1.53172),  # 1
        (32.843, 1.28, None),
        (-18.916, 1.39, 1.73077),
        (-74.92, 1.79, None),
        (-66.046, 2.03, 1.48749),  # 5
        (-15.222, 0.1, None),
        (-317.259, 2.78, 1.51633),
        (-10.337, 1.48, 1.84666),
        (-12.937, d9, None),
        (-33.749, 2.65, 1.58547),  # 10
        (-15.581, 2.59, None),
        (-11.092, 1.33, 1.72),
        (-38.299, 3.21, None),
        (-10.954, 1.42, 1.6779),
        (-23.249, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5278699A/example-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
