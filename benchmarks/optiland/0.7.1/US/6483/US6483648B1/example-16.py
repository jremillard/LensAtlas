"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.52 to 4.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.9, 13.829, 1.14, 17.013, 32.026652),
    2: (20.182, 5.713, 9.817, 11.229, 43.979987),
    3: (35.0, 1.122, 38.094, 0.15, 47.579339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.9431e-06, -1.6805e-08, 2.9386e-10, 0.0),
    8: (0.0, -8.8064e-06, -3.8046e-08, -1.6882e-09, 4.4823e-12),
    15: (0.0, -5.0081e-05, -6.4167e-08, 1.8107e-10, 3.788e-12),
    16: (0.0, -7.1882e-06, -2.3229e-08, -6.0073e-10, 3.788e-12),
    22: (0.0, -2.0848e-06, -6.4374e-09, 3.8678e-11, 1.6757e-13),
    23: (0.0, 1.449e-05, -1.0858e-08, 9.0082e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (85.33, 1.0, 1.84666),  # 1
        (46.98, 8.3, 1.60311),
        (-1063.508, 0.1, None),
        (41.824, 4.7, 1.497),
        (249.075, d5, None),  # 5
        (135.18, 0.85, 1.8044),
        (14.859, 5.446, None),
        (-33.108, 0.85, 1.7725),
        (27.342, 0.1, None),
        (25.241, 4.7, 1.84666),  # 10
        (-32.138, 4.43, None),
        (-20.508, 0.75, 1.6968),
        (51.683, d13, None),
        (INF, 0.85, None),
        (19.422, 3.75, 1.497),  # 15
        (-22.918, d16, None),
        (-50.167, 0.75, 1.6516),
        (65.609, d18, None),
        (38.189, 4.98, 1.497),
        (-20.431, 0.7, 1.72151),  # 20
        (-49.533, 0.1, None),
        (37.598, 8.681, 1.497),
        (-148.01, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-16")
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
