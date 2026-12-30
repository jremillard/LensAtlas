"""Infrared zoom lens, 4 elements, 14.03 to 40 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (11.174, 27.361, 18.252, 1.568, 17.997),
    2: (25.9, 12.635, 18.25, 1.57, 17.997),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-28.4716, 7.71619e-07, -1.83338e-10),
    3: (46.833, 6.2711e-06, 8.16225e-08),
    4: (5.3703, -6.48539e-06, 8.36406e-08),
    5: (-17.5202, 5.79215e-06, -3.49341e-07),
    6: (-4.3024, -3.40467e-05, -2.12849e-07),
    8: (100.0156, 1.44689e-06, -6.95217e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (168.0078, d2, None),
        (-101.6133, 2.0, 4.0032),
        (67.9744, d4, None),
        (37.8944, 3.0, 4.0032),  # 5
        (51.6729, d6, None),
        (49.0, 3.0, 4.0032),
        (168.5145, d8, None),
        (INF, 1.0, 4.0032),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-1")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
