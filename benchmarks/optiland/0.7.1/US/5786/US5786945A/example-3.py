"""Zoom lens, 5 elements, 38.86 to 69.61 mm, f/6.18 to 11.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (12.059, 6.650873),
    2: (6.131, 19.87542),
    3: (1.386, 38.838875),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -7.1095e-05, -3.9148e-07, 2.2338e-09, -1.6434e-11),
    8: (0.0, 4.6674e-05, 3.3916e-07, -1.9893e-09, 2.3819e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (16.3766, 2.2185, 1.49241),  # 1
        (29.1989, 1.2813, None),
        (47.7565, 1.4521, 1.58423),
        (17.2215, 6.0409, None),
        (62.9062, 5.0107, 1.51633),  # 5
        (-15.5682, 0.6683, None),
        (INF, d7, None),
        (-74.6094, 3.2627, 1.49241),
        (-87.7749, 7.6275, None),
        (-10.6889, 1.9893, 1.49241),  # 10
        (-33.2819, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-3")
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
