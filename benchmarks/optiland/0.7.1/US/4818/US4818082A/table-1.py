"""Zoom lens, 8 elements, 36.2 to 101.03 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d14, d15
    1: (43.94, 0.5, 1.0, 41.0),
    2: (26.0, 1.71, 3.0, 47.62),
    3: (0.57, 8.23, 8.5, 69.03),
}


def rows(d6, d9, d14, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (104.8, 2.0, 1.8061),  # 1
        (24.03, 10.33, None),
        (-39.33, 2.0, 1.834),
        (-130.03, 0.1, None),
        (176.34, 5.0, 1.80518),  # 5
        (-59.04, d6, None),
        (36.02, 6.65, 1.64),
        (-35.1, 1.4, 1.84666),
        (-63.03, d9, None),
        (18.81, 6.0, 1.48749),  # 10
        (34.18, 7.3, None),
        (-111.03, 1.0, 1.8042),
        (10.86, 3.5, 1.50137),
        (-168.92, d14, None),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4818082A/table-1")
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
