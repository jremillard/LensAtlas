"""Endoscope objective, 7 elements, 1 to 1.045 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d10, d13
    1: (9.0, 0.5856, 0.2163, 1.2876),
    2: (0.8, 0.2611, 0.5409, 1.2876),
}


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.3021, 1.883),  # 1
        (0.9265, 0.3879, None),
        (INF, 0.1492, 1.52287),
        (INF, d4, None),
        (2.4685, 0.3357, 1.801),  # 5
        (-2.4685, 0.2914, None),
        (INF, 0.2984, 1.514),
        (INF, 0.317, None),
        (INF, 0.3916, 1.744),
        (-0.8146, d10, None),  # 10
        (-0.5602, 0.2238, 1.7552),
        (INF, 0.5595, 1.755),
        (-1.1197, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433937B1/embodiment-1")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
