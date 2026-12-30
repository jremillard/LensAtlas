"""Zoom lens, 9 elements, 39 to 135 mm, f/4.6 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.13, 14.66, 10.07),
    2: (9.85, 8.33, 29.45),
    3: (18.63, 3.22, 65.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 3.3482e-05, 0.0, 0.0),
    14: (0.0, 7.5727e-05, 1.4211e-07, 3.5816e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-27.434, 1.5, 1.84666),  # 1
        (-36.338, 0.1, None),
        (45.392, 3.22, 1.48749),
        (-45.392, d4, None),
        (-18.075, 1.5, 1.883),  # 5
        (33.467, 0.2, None),
        (19.425, 2.2, 1.834),
        (10.59, 4.0, 1.68893),
        (-45.756, 1.53, None),
        (28.142, 2.0, 1.84666),  # 10
        (14.75, 3.6, 1.66625),
        (-22.786, 1.0, None),
        (INF, d13, None),
        (-43.507, 2.95, 1.58547),
        (-22.619, 3.25, None),  # 15
        (-10.574, 1.5, 1.6968),
        (-353.285, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969880A/example-2")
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
