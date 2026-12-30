"""Zoom lens, 9 elements, 36 to 102 mm, f/3.5 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (17.874, 1.012902),
    2: (9.099, 19.09355),
    3: (1.437, 63.82675),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (27.343, 2.4, 1.62374),  # 1
        (37.529, 3.1, None),
        (-25.763, 5.35, 1.80411),
        (-3027.536, 0.2, None),
        (23.686, 2.55, 1.79631),  # 5
        (12.077, 9.0, 1.53996),
        (-33.98, 0.2, None),
        (42.389, 1.9, 1.5168),
        (9484.102, 1.05, None),
        (INF, 1.25, None),  # 10
        (228.224, 1.25, 1.50137),
        (-48.239, d12, None),
        (-33.349, 2.5, 1.80411),
        (-20.377, 2.7, None),
        (-22.978, 1.2, 1.78797),  # 15
        (-180.375, 6.5, None),
        (-14.675, 1.2, 1.62041),
        (-28.229, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5229887A/embodiment-7")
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
