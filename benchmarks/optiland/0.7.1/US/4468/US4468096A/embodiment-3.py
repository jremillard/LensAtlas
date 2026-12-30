"""Zoom lens, 14 elements, 71.8 to 204 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d24
    1: (2.418, 30.615, 20.115, 40.034694),
    2: (36.218, 14.033, 2.897, 40.033735),
    3: (45.806, 0.668, 6.674, 40.033808),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (93.5, 1.6, 1.80518),  # 1
        (65.0, 9.5, 1.44679),
        (-239.12, 0.1, None),
        (86.988, 4.5, 1.4645),
        (287.046, d5, None),  # 5
        (-264.85, 0.9, 1.78797),
        (46.8, 6.5, 1.75692),
        (-40.029, 0.9, 1.58913),
        (43.15, 4.8, None),
        (-40.0, 1.0, 1.6516),  # 10
        (-1435.334, d11, None),
        (130.0, 5.5, 1.56384),
        (-28.8, 0.9, 1.80518),
        (-51.115, d14, None),
        (33.6, 5.1, 1.62041),  # 15
        (120.0, 4.0, None),
        (-249.756, 2.0, 1.79504),
        (-6606.577, 36.5, None),
        (118.3, 3.0, 1.51454),
        (-189.871, 4.0, None),  # 20
        (-23.2, 2.3, 1.80411),
        (-61.32, 0.1, None),
        (58.0, 4.0, 1.60342),
        (455.664, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4468096A/embodiment-3")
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
