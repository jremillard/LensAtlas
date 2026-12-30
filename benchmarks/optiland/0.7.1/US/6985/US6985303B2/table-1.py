"""Zoom lens, 18 elements, 4.43 to 60.25 mm, f/1.63 to 2.43. Optiland 0.7.1.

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
    1: (1.0, 50.4, 2.57, 8.25837),
    2: (21.57, 22.56, 9.84, 8.268908),
    3: (30.15, 3.23, 20.59, 8.277722),
}


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (406.72, 1.22, 1.84665),  # 1
        (48.01, 5.74, None),
        (127.13, 6.1, 1.72916),
        (-110.25, 0.1, None),
        (40.92, 7.62, 1.755),  # 5
        (-510.03, d6, None),
        (73.64, 0.8, 1.83481),
        (15.19, 2.78, None),
        (-327.65, 0.8, 1.834),
        (46.55, 2.89, None),  # 10
        (-15.28, 0.8, 1.7859),
        (21.88, 4.32, 1.80517),
        (-33.32, d13, None),
        (INF, 2.0, None),
        (-289.59, 2.53, 1.64417),  # 15
        (-28.69, 0.1, None),
        (35.36, 4.78, 1.58804),
        (-18.63, 0.8, 1.84665),
        (-36.89, d19, None),
        (-22.23, 0.8, 1.7725),  # 20
        (10.0, 3.93, 1.84665),
        (40.98, 11.05, None),
        (-25.79, 0.8, 1.845),
        (22.75, 5.35, 1.51499),
        (-19.8, 1.0, None),  # 25
        (29.6, 4.88, 1.497),
        (-28.56, 0.5, None),
        (-921.11, 1.0, 1.8061),
        (19.66, 5.36, 1.497),
        (-28.94, 0.1, None),  # 30
        (37.0, 2.86, 1.73253),
        (-265.48, 0.0, None),
        (INF, 21.0, 1.70154),
        (INF, 6.75, 1.51633),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6985303B2/table-1")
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
