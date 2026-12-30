"""Zoom lens, 11 elements, 29.012 to 86.971 mm, f/3.8 to 10.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (2.4, 9.5, 8.519326),
    2: (10.35, 1.56, 54.07398),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-26.814, 1.8, 1.84666),  # 1
        (-45.966, 0.1, None),
        (247.331, 3.5, 1.62041),
        (-30.106, d4, None),
        (-18.046, 0.85, 1.7859),  # 5
        (7.977, 3.29, 1.72825),
        (-119.902, 0.1, None),
        (20.655, 4.37, 1.5168),
        (-8.976, 6.4, 1.834),
        (-13.847, 0.1, None),  # 10
        (34.184, 2.5, 1.5168),
        (-12.808, 0.8, 1.84666),
        (-33.35, 1.2, None),
        (INF, d14, None),
        (387.524, 3.05, 1.7552),  # 15
        (-16.752, 0.1, None),
        (-23.738, 1.0, 1.7725),
        (92.829, 3.65, None),
        (-11.093, 1.2, 1.757),
        (-382.204, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5724192A/embodiment-1")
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
