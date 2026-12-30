"""Zoom lens, 16 elements, 25.5 to 124 mm, f/3.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d28
    1: (1.0, 11.328, 26.532, 39.97413),
    2: (9.993, 6.959, 15.013, 51.20186),
    3: (30.52, 3.333, 3.717, 57.2837),
    4: (35.169, 0.292, 0.5, 67.34683),
}


def rows(d6, d14, d19, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (142.69, 3.0, 1.805),  # 1
        (46.13, 0.4, None),
        (46.01, 13.33, 1.487),
        (-487.79, 0.1, None),
        (44.75, 6.94, 1.806),  # 5
        (145.88, d6, None),
        (106.19, 2.0, 1.847),
        (-73.61, 1.5, 1.834),
        (12.93, 5.26, None),
        (-49.58, 2.0, 1.835),  # 10
        (39.03, 0.2, None),
        (21.94, 14.07, 1.717),
        (-13.02, 2.0, 1.806),
        (584.71, d14, None),
        (INF, 2.05, None),  # 15
        (31.39, 1.5, 1.805),
        (23.71, 1.58, None),
        (31.06, 4.55, 1.487),
        (-51.85, d19, None),
        (43.25, 6.0, 1.487),  # 20
        (-70.85, 0.2, None),
        (27.36, 10.0, 1.487),
        (-43.76, 2.0, 1.541),
        (23.42, 2.0, None),
        (45.83, 2.05, 1.786),  # 25
        (16.77, 11.0, 1.511),
        (-18.3, 2.0, 1.806),
        (-52.02, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256381A/table-vii")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
