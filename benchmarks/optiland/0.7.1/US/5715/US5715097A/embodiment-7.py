"""Zoom lens, 10 elements, 41 to 78 mm, f/3.5 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d20
    1: (25.33128, 4.99987, 44.414882),
    2: (12.15658, 15.99237, 44.415778),
    3: (1.99968, 32.11467, 44.417439),
}


def rows(d6, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (68.8469, 1.6, 1.65844),  # 1
        (18.6778, 8.3, None),
        (-68.8979, 1.1, 1.6968),
        (129.2316, 0.5, None),
        (35.5473, 3.3, 1.69895),  # 5
        (417.8897, d6, None),
        (24.5488, 3.8, 1.6228),
        (-39.0, 1.0, 1.72342),
        (-298.9188, 1.0, None),
        (19.9715, 1.0, 1.7552),  # 10
        (14.7779, 8.69867, None),
        (INF, 0.5, None),
        (15.6193, 4.0, 1.54813),
        (117.4072, 1.0, None),
        (-127.1742, 6.0, 1.7495),  # 15
        (16.0323, 1.5, None),
        (30.3911, 4.5, 1.67003),
        (-68.1296, d18, None),
        (76.4014, 1.5, 1.64),
        (54.2347, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715097A/embodiment-7")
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
