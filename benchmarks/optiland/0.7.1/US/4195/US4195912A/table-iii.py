"""Zoom lens, 7 elements, 1 to 1.6618 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14
    1: (0.9693, 1.0921),
    2: (0.0234, 1.4318),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (2.15763, 0.0374, 1.68893),  # 1
        (0.60114, 0.1591, None),
        (44.8368, 0.0281, 1.62041),
        (1.1906, 0.0047, None),
        (0.78579, 0.1404, 1.69895),  # 5
        (9.49502, d6, None),
        (0.65685, 0.0702, 1.6935),
        (21.5609, 0.0047, None),
        (0.52625, 0.0655, 1.6779),
        (0.96597, 0.1296, None),  # 10
        (-4.79524, 0.04679, 1.80518),
        (0.41378, 0.1123, None),
        (1.48136, 0.131, 1.61293),
        (-0.99788, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4195912A/table-iii")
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
print(json.dumps(out))
