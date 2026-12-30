"""Zoom lens, 11 elements, 39.5 to 130 mm, f/3.9 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.067, 9.769, 8.5),
    2: (9.09, 3.746, 30.54),
    3: (11.836, 1.0, 56.995),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-45.472, 1.5, 1.84666),  # 1
        (-105.785, 0.15, None),
        (85.583, 2.6, 1.497),
        (-133.005, 0.15, None),
        (41.913, 3.7, 1.497),  # 5
        (-64.302, d6, None),
        (-25.216, 1.0, 1.7725),
        (14.911, 3.0, 1.69895),
        (-74.331, 9.71, None),
        (40.637, 2.65, 1.48749),  # 10
        (-29.525, 0.15, None),
        (83.27, 4.25, 1.48749),
        (-11.927, 1.2, 1.84666),
        (-19.73, d14, None),
        (-47.721, 3.11, 1.80518),  # 15
        (-18.417, 0.15, None),
        (-25.781, 1.2, 1.64),
        (69.2, 4.95, None),
        (-12.485, 1.5, 1.7725),
        (-71.822, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5566026A/table-2")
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
