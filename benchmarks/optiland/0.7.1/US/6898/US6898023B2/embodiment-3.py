"""Zoom lens, 6 elements, 3.35 to 6.44 mm, f/2.86 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d6, d15, d17
    1: (1.2, 5.7, 4.628, 1.0),
    2: (2.299, 2.281, 6.948, 1.0),
    3: (1.252, 1.035, 9.241, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.20787, -0.00169678, 7.620015e-05, -6.060053e-06, -6.619714e-07),
    8: (-1.0, -0.0006213306, 8.818258e-05, -5.543206e-06, -1.293282e-06),
}  # fmt: skip


def rows(d4, d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-315.429, 1.25, 1.50914),  # 1
        (4.214, 1.7, None),
        (INF, 4.8, 1.50914),
        (INF, d4, None),
        (-7.52, 1.25, 1.50914),  # 5
        (-37.321, d6, None),
        (INF, 0.0, None),
        (6.687, 2.1, 1.68893),
        (-11.062, 0.2, None),
        (6.81, 1.85, 1.5168),  # 10
        (-6.81, 0.0, None),
        (-6.81, 0.8, 1.80518),
        (4.416, 1.0, None),
        (10.599, 2.0, 1.50914),
        (-6.099, d15, None),  # 15
        (INF, 1.2, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6898023B2/embodiment-3")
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
