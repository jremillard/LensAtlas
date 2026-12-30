"""Macro lens, 9 elements, 121.03 to 105.93 mm, f/3.8 to 6.1. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d11, d17
    1: (INF, 1.5, 2.5, 76.005997),
    2: (167.687, 24.65, 24.66, 96.833552),
}


def rows(d10, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (65.062, 5.42, 1.7859),  # 1
        (172.275, 5.23, None),
        (31.424, 5.51, 1.618),
        (53.142, 2.1, 1.53287),
        (20.068, 15.77, None),  # 5
        (7732.467, 3.67, 1.48749),
        (-44.02, 3.25, None),
        (-24.226, 4.0, 1.65165),
        (-561.977, 8.3, 1.736),
        (-28.393, d10, None),  # 10
        (INF, d11, None),
        (362.574, 2.1, 1.78184),
        (62.188, 2.37, None),
        (624.291, 2.3, 1.52),
        (94.883, 16.43, None),  # 15
        (104.157, 5.0, 1.7859),
        (-304.447, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154324A/embodiment-2")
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
