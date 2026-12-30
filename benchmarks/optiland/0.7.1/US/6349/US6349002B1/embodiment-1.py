"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.65 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d11, d15
    1: (17.49999, 1.0169, 3.339828),
    2: (11.72115, 4.75965, 3.339835),
    3: (7.7076, 9.70568, 3.339854),
}


def rows(d3, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (250.7205, 2.5, 1.84666),  # 1
        (-33.0184, 1.1, 1.713),
        (11.6616, d3, None),
        (INF, 1.8, None),
        (23.8807, 1.7, 1.72916),  # 5
        (-15.9672, 0.2, None),
        (5.6032, 3.0, 1.62588),
        (-12.0778, 1.6, 1.84666),
        (4.268, 1.1, None),
        (-9.4109, 3.3, 1.72916),  # 10
        (-8.8798, d11, None),
        (21.9677, 2.5, 1.72916),
        (-21.9677, 0.5, None),
        (INF, 3.34, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6349002B1/embodiment-1")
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
