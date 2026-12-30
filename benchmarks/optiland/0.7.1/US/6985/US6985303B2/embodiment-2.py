"""Zoom lens, 18 elements, 4.43 to 60.24 mm, f/1.63 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (1.0, 50.39, 2.59, 3.231873),
    2: (22.01, 22.35, 9.62, 3.246147),
    3: (30.82, 3.1, 20.06, 3.236502),
}


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (335.06, 1.22, 1.84665),  # 1
        (48.22, 6.07, None),
        (127.48, 5.99, 1.72915),
        (-114.07, 0.1, None),
        (40.88, 7.62, 1.73465),  # 5
        (-527.12, d6, None),
        (72.63, 0.8, 1.8348),
        (14.6, 2.77, None),
        (-1990.44, 0.8, 1.834),
        (49.26, 2.87, None),  # 10
        (-14.98, 0.8, 1.80439),
        (21.99, 4.29, 1.84665),
        (-34.13, d13, None),
        (INF, 2.0, None),
        (-281.18, 2.53, 1.67429),  # 15
        (-28.66, 0.1, None),
        (35.18, 4.73, 1.59766),
        (-18.87, 0.8, 1.84665),
        (-38.85, d19, None),
        (-22.2, 0.8, 1.79021),  # 20
        (9.6, 4.03, 1.84665),
        (43.27, 10.65, None),
        (-25.28, 0.8, 1.845),
        (21.83, 5.4, 1.51499),
        (-19.58, 1.0, None),  # 25
        (29.7, 4.99, 1.497),
        (-26.71, 0.5, None),
        (-654.09, 1.0, 1.80609),
        (19.41, 5.4, 1.497),
        (-28.79, 0.1, None),  # 30
        (37.81, 2.87, 1.72607),
        (-220.36, 5.0, None),
        (INF, 21.0, 1.70154),
        (INF, 6.75, 1.51633),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985303B2/embodiment-2")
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
