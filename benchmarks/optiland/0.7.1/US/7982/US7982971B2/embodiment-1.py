"""Zoom lens, 17 elements, 4.60 to 64.40 mm, f/1.60. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (0.98, 47.04, 1.68),
    2: (36.39, 7.92, 5.39),
    3: (46.42, 3.5, -0.22),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (-280.52378, 2.2, 1.84666),  # 1
        (95.72186, 5.37139, None),
        (129.29033, 10.08155, 1.48749),
        (-129.29033, 6.06658, None),
        (136.82598, 8.38271, 1.651597),  # 5
        (-177.38635, 0.2, None),
        (49.19551, 5.38151, 1.772499),
        (114.97449, d8, None),
        (84.41111, 0.8, 1.882997),
        (11.33433, 5.21397, None),  # 10
        (-43.1395, 0.7, 1.882997),
        (54.90768, 1.41261, None),
        (25.48191, 3.88495, 1.84666),
        (-46.51763, 0.19984, None),
        (-86.13469, 0.7, 1.834807),  # 15
        (74.51812, d16, None),
        (-24.76433, 0.6, 1.834),
        (42.27023, 1.8016, 1.92286),
        (-318.79066, d19, None),
        (INF, 3.09512, None),  # 20
        (6259.58361, 3.60207, 1.698947),
        (-21.74167, 1.51333, None),
        (-169.043, 5.21654, 1.548141),
        (-12.79678, 0.75, 1.882997),
        (-1196.00951, 3.50013, None),  # 25
        (25.88573, 5.40539, 1.518229),
        (-62.86568, 17.47813, None),
        (120.462, 0.525, 1.84666),
        (18.14901, 1.38902, None),
        (22.95995, 4.8356, 1.518229),  # 30
        (-33.70951, 0.19994, None),
        (19.28181, 5.23666, 1.48749),
        (-130.19637, 4.725, None),
        (INF, 21.0, 1.701536),
        (INF, 6.75, 1.51633),  # 35
        (INF, 5.7, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7982971B2/embodiment-1")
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
