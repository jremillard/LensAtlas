"""Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.9 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d7, d16, d22
    1: (16.4238, 11.0, 8.531, 1.029913),
    2: (1.2, 11.0, 16.2158, 1.015575),
    3: (1.2, 3.6711, 26.8626, 0.987812),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9, 0.00011806, 7.9398e-07, -2.2635e-09, 7.9549e-11),
    9: (0.0, -6.6595e-05, -3.2353e-07, 3.3464e-09, -1.0176e-10),
    17: (0.0, -1.1657e-05, 1.1014e-06, -2.629e-08, 2.7356e-10),
}  # fmt: skip


def rows(d6, d7, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.3278, 1.7, 1.74001),  # 1
        (8.1533, 5.75, None),
        (-174.3801, 0.9, 1.48749),
        (23.4928, 2.4, None),
        (17.9444, 3.2, 1.84666),  # 5
        (33.9654, d6, None),
        (INF, d7, None),
        (INF, 0.5, None),
        (10.3019, 2.55, 1.66547),
        (-69.616, 0.1, None),  # 10
        (14.8088, 2.55, 1.60562),
        (-14.8001, 2.0, 1.801),
        (7.8543, 0.9, None),
        (27.6364, 0.9, 1.801),
        (8.6622, 2.7, 1.61272),  # 15
        (-25.3313, d16, None),
        (29.5916, 2.3, 1.66547),
        (-258.5473, 1.922, None),
        (INF, 2.76, 1.4585),
        (INF, 1.441, None),  # 20
        (INF, 0.5, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771430B2/example-5")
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
