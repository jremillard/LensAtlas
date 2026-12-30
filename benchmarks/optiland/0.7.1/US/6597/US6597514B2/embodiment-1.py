"""Zoom lens, 7 elements, 28.97 to 77.35 mm, f/5.72 to 9.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (14.403, 6.014936),
    2: (6.753, 26.980988),
    3: (2.695, 56.677543),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.5128e-05, -4.1599e-07, -2.9008e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.4457, 2.34, 1.834),  # 1
        (-2617.0154, 0.2, None),
        (35.3601, 5.3, 1.51633),
        (-114.6869, 1.04, None),
        (-106.7032, 2.3, 1.52542),  # 5
        (-41.9563, 0.5, None),
        (25.7257, 4.1, 1.48749),
        (-16.5796, 1.0, None),
        (INF, d9, None),
        (-57.2854, 3.0, 1.51633),  # 10
        (-20.3704, 0.35, None),
        (-34.046, 1.4, 1.53172),
        (-72.9473, 4.1, None),
        (-13.4098, 1.72, 1.713),
        (-449.2453, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597514B2/embodiment-1")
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
