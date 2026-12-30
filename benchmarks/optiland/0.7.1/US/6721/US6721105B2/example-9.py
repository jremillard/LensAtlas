"""Zoom lens, 14 elements, 9.17 to 69.07 mm, f/2.9 to 4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d29
    1: (1.6978, 27.1095, 6.2411, 2.3722, 1.032171),
    2: (17.4661, 11.226, 1.3151, 17.376, 1.032145),
    3: (30.9448, 2.572, 1.4085, 24.4561, 1.032028),
}


def rows(d5, d12, d19, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (112.4351, 1.3, 1.84666),  # 1
        (46.604, 4.1, 1.788),
        (-1133.2893, 0.1, None),
        (33.8557, 3.15, 1.49782),
        (95.7487, d5, None),  # 5
        (108.3076, 1.2, 1.804),
        (10.0068, 4.3, None),
        (-29.0221, 0.9, 1.72916),
        (21.5697, 1.7, 1.84666),
        (36.0418, 0.7, None),  # 10
        (22.213, 2.1, 1.84666),
        (133.939, d12, None),
        (INF, 0.5, None),
        (19.0286, 3.05, 1.49782),
        (-26.3022, 0.2, None),  # 15
        (14.4696, 4.9, 1.757),
        (43.2842, 0.75, None),
        (-27.1397, 0.9, 1.68893),
        (15.2385, d19, None),
        (28.7363, 0.9, 1.83481),  # 20
        (10.1303, 3.85, 1.51823),
        (-21.2189, d22, None),
        (27.6733, 3.0, 1.804),
        (-78.346, 1.0, 1.84666),
        (103.6796, 5.564, None),  # 25
        (INF, 2.76, 1.51633),
        (INF, 2.47, None),
        (INF, 0.5, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6721105B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
