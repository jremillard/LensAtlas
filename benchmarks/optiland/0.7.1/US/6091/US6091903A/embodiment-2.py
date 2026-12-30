"""Lens with several focus positions, 9 elements, 123.03 to 106.78 mm, f/4 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (INF, 2.5, 73.04107),
    2: (174.0368, 46.25, 102.1506),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (65.772, 6.0, 1.7859),  # 1
        (157.715, 3.15, None),
        (31.485, 7.43, 1.618),
        (78.328, 2.1, 1.54072),
        (19.348, 18.08, None),  # 5
        (-568.389, 3.56, 1.48749),
        (-40.259, 2.44, None),
        (-23.313, 3.18, 1.64769),
        (-212.213, 8.18, 1.734),
        (-27.323, 1.5, None),  # 10
        (INF, d11, None),
        (175.681, 2.1, 1.7725),
        (53.55, 14.5, None),
        (-288.38, 3.0, 1.58913),
        (288.38, 5.18, None),  # 15
        (102.818, 4.87, 1.7859),
        (-356.902, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091903A/embodiment-2")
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
