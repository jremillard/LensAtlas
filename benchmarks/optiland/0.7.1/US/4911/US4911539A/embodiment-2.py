"""Zoom lens, 9 elements, 36.039 to 78.001 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (10.3375, 10.499345),
    2: (4.8675, 28.379452),
    3: (1.4775, 52.362449),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (15.5, 3.0, 1.6516),  # 1
        (19.047, 2.5, None),
        (-24.067, 1.5, 1.79668),
        (9.242, 5.0, 1.57501),
        (-42.5, 0.6, None),  # 5
        (27.0, 5.4, 1.6968),
        (-12.629, 1.5, 1.86074),
        (-19.699, 2.66, None),
        (-50.0, 1.2, 1.6727),
        (-31.174, d10, None),  # 10
        (-28.1, 2.7, 1.79504),
        (-14.0, 1.3, None),
        (-14.0, 1.2, 1.80384),
        (-25.24, 2.5, None),
        (-12.929, 1.3, 1.79668),  # 15
        (-55.498, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-2")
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
