"""Zoom lens, 16 elements, 11.33 to 86.36 mm, f/1.25 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.57  # no value depends on it

POSITIONS = {  # d5, d10, d13, d31
    1: (0.8, 29.6804, 3.8195, 8.258757),
    2: (19.7869, 8.2612, 6.2519, 8.208591),
    3: (30.467, 3.3609, 0.4721, 8.146092),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (162.536, 1.6, 1.84666),  # 1
        (47.894, 8.6, 1.713),
        (-147.707, 0.2, None),
        (36.045, 4.6, 1.713),
        (75.617, d5, None),  # 5
        (43.488, 0.8, 1.7725),
        (14.053, 5.4, None),
        (-18.57, 0.7, 1.713),
        (18.57, 3.1, 1.84666),
        (-386.793, d10, None),  # 10
        (-21.073, 0.8, 1.6968),
        (365.76, 1.6, 1.69895),
        (-147.18, d13, None),
        (-120.0, 2.3, 1.62299),
        (-44.64, 0.2, None),  # 15
        (179.207, 7.0, 1.62299),
        (-27.37, 2.9, None),
        (63.851, 5.0, 1.713),
        (-65.49, 2.4, None),
        (-27.949, 1.2, 1.84666),  # 20
        (-101.616, 0.2, None),
        (24.224, 4.6, 1.48749),
        (76.856, 13.85, None),
        (-531.485, 3.0, 1.50137),
        (-41.375, 0.2, None),  # 25
        (29.216, 1.0, 1.84666),
        (12.025, 1.85, None),
        (14.338, 6.2, 1.58144),
        (-83.659, 5.0, None),
        (INF, 5.1, 1.51633),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5061051A/example-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:29]))
out["f_g51"] = focal_length(build(table[17:23]))
out["f_g52"] = focal_length(build(table[23:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
