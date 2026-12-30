"""Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.5-5.8, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.93  # no value depends on it

POSITIONS = {  # d9, d12, d17, d20, d26
    1: (18.61, 27.54, 2.44, 15.4, 39.38),
    2: (15.12, 13.6, 2.45, 15.38, 48.08),
    3: (8.93, 3.92, 6.47, 11.37, 59.74),
    4: (1.52, 3.1, 15.53, 2.3, 74.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.5448e-06, 8.7109e-09, -2.5017e-11),
    21: (-1.0, -2.5469e-05, 3.1819e-09, -1.0737e-11),
}  # fmt: skip


def rows(d9, d12, d17, d20, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (71.009, 1.6, 1.804),  # 1
        (21.734, 0.3, 1.527),
        (17.586, 6.4, None),
        (41.805, 1.6, 1.7725),
        (25.044, 7.89, None),  # 5
        (-82.736, 1.5, 1.6968),
        (82.736, 0.12, None),
        (41.175, 4.16, 1.84666),
        (196.553, d9, None),
        (67.632, 4.64, 1.56732),  # 10
        (-24.451, 1.6, 1.8061),
        (-97.694, d12, None),
        (61.623, 4.31, 1.51633),
        (-31.194, 0.2, None),
        (35.96, 5.18, 1.51633),  # 15
        (-23.33, 1.3, 1.8061),
        (-539.305, d17, None),
        (-66.396, 2.4, 1.80518),
        (-28.215, 1.3, 1.7725),
        (92.939, d20, None),  # 20
        (-153.678, 0.3, 1.527),
        (-118.608, 5.68, 1.6516),
        (-21.85, 1.61, None),
        (-98.915, 1.5, 1.834),
        (28.49, 6.35, 1.56384),  # 25
        (-88.596, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6885506B2/embodiment-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
