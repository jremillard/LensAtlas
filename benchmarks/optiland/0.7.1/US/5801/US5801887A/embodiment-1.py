"""Zoom lens, 10 elements, 46.3 to 72.8 mm, f/4.09 to 5.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d22
    1: (19.70929, 17.75357),
    2: (8.6012, 26.325266),
    3: (2.00066, 34.333866),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (152.6938, 2.0, 1.796681),  # 1
        (27.4491, 9.0, None),
        (763.5595, 2.0, 1.772789),
        (87.489, 1.95, None),
        (43.7638, 4.5, 1.804581),  # 5
        (147.3041, d6, None),
        (94.9146, 3.3, 1.61272),
        (-47.9371, 0.1, None),
        (33.9272, 4.1, 1.58913),
        (3625.2475, 1.3, None),  # 10
        (-41.7168, 2.5, 1.79504),
        (95.4478, 1.4, None),
        (-51.9798, 2.5, 1.5168),
        (-27.7921, 4.0, None),
        (INF, 2.5, None),  # 15
        (INF, 8.0, None),
        (-546.7999, 4.0, 1.5168),
        (-44.463, 26.4, None),
        (-20.4727, 2.0, 1.796681),
        (-42.1461, 0.1, None),  # 20
        (-1444.5685, 3.8, 1.772789),
        (-160.14, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5801887A/embodiment-1")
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
