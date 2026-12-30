"""Zoom lens, 9 elements, 36 to 78.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (15.4856, 4.468188),
    2: (6.5967, 23.667673),
    3: (1.0017, 50.120129),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (18.349, 3.8, 1.6516),  # 1
        (32.866, 2.4, None),
        (-32.102, 2.35, 1.79668),
        (9.618, 6.9, 1.57501),
        (-110.913, 0.7, None),  # 5
        (36.971, 4.0, 1.6516),
        (-13.901, 2.0, 1.86074),
        (-18.823, 2.254, None),
        (93.159, 1.0, 1.75692),
        (163.432, d10, None),  # 10
        (-30.371, 2.5, 1.80384),
        (-17.423, 1.8, None),
        (-18.902, 1.2, 1.80384),
        (-44.273, 5.0, None),
        (-16.123, 1.2, 1.7481),  # 15
        (-41.624, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4911539A/embodiment-5")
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
