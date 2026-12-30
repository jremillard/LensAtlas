"""Zoom lens, 8 elements, 1 to 1.40624 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (0.64716, 0.958176),
    2: (0.026095, 1.128716),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-4.27439, 0.041752, 1.68893),  # 1
        (2.13568, 0.107043, None),
        (-2.86159, 0.036533, 1.51633),
        (2.34037, 0.058975, None),
        (10.3721, 0.085331, 1.80518),  # 5
        (-2.45025, d6, None),
        (0.87675, 0.076459, 1.62041),
        (2.6544, 0.005219, None),
        (0.54365, 0.092899, 1.62041),
        (1.31794, 0.005219, None),  # 10
        (0.46186, 0.076459, 1.734),
        (0.96085, 0.020221, None),
        (2.50278, 0.077764, 1.80518),
        (0.33498, 0.05219, None),
        (20.0732, 0.039926, 1.80518),  # 15
        (-1.43775, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US4294521A/example-3")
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
out["f_front"] = focal_length(build(table[0:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
