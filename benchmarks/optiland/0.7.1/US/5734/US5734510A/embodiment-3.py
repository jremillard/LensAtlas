"""Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d19
    1: (12.79, 18.97, 38.969945),
    2: (19.06, 1.46, 80.606528),
}


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (64.466, 3.9, 1.762),  # 1
        (-1507.058, 2.41, None),
        (34.043, 3.68, 1.618),
        (74.998, 1.57, None),
        (276.982, 1.5, 1.7495),  # 5
        (29.91, d6, None),
        (-25.49, 1.8, 1.71736),
        (-189.152, 9.64, 1.804),
        (-35.637, 0.15, None),
        (305.949, 4.15, 1.734),  # 10
        (-68.878, 1.0, None),
        (INF, d12, None),
        (285.56, 2.99, 1.801),
        (-105.285, 6.08, None),
        (-95.905, 1.5, 1.883),  # 15
        (24.233, 3.0, 1.5927),
        (70.244, 6.75, None),
        (39.358, 3.2, 1.60562),
        (85.498, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5734510A/embodiment-3")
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
