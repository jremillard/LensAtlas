"""Zoom lens, 10 elements, 36.041 to 78.006 mm, f/3.6 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (10.2852, 10.11332),
    2: (4.8152, 28.03579),
    3: (1.4252, 52.10999),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (20.8, 2.95, 1.53172),  # 1
        (44.238, 1.4, None),
        (-25.399, 1.5, 1.80411),
        (135.109, 1.2, None),
        (-15.682, 2.0, 1.60342),  # 5
        (-21.045, 0.2, None),
        (110.078, 3.0, 1.80384),
        (-40.019, 0.2, None),
        (38.982, 4.0, 1.51823),
        (-10.289, 1.0, 1.86074),  # 10
        (-17.201, 2.56, None),
        (-87.498, 1.2, 1.7552),
        (-44.78, d13, None),
        (-39.678, 2.7, 1.79504),
        (-14.835, 1.66, None),  # 15
        (-12.767, 1.4, 1.878),
        (-46.252, 1.9, None),
        (-17.23, 1.3, 1.80411),
        (-44.431, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-14")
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
