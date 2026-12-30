"""Zoom lens, 7 elements, 36.224 to 67.628 mm, f/4.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.2058, 6.999608),
    2: (6.7786, 21.750655),
    3: (2.372, 40.631862),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (18.5972, 2.5416, 1.744),  # 1
        (43.5788, 1.5237, None),
        (-21.2277, 1.6115, 1.8044),
        (21.6777, 0.808, None),
        (26.8685, 7.0289, 1.56873),  # 5
        (-18.6121, 0.15, None),
        (42.5743, 2.6665, 1.56873),
        (-43.5531, 1.4148, None),
        (INF, d9, None),
        (-156.688, 2.5954, 1.53172),  # 10
        (-20.5544, 0.19, None),
        (-47.2134, 1.2, 1.741),
        (102.9265, 5.3343, None),
        (-12.6006, 1.75, 1.72916),
        (-31.0876, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838669A/embodiment-4")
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
