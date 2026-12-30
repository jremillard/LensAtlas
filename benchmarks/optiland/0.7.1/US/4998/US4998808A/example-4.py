"""Zoom lens, 9 elements, 36.044 to 78.007 mm, f/3.6 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.8399, 9.377537),
    2: (4.8909, 27.623826),
    3: (1.5849, 49.567034),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (17.966, 2.9, 1.54814),  # 1
        (38.705, 1.8, None),
        (-25.215, 2.0, 1.79631),
        (18.736, 0.3, None),
        (25.395, 6.0, 1.58144),  # 5
        (-40.028, 0.6, None),
        (30.293, 4.6, 1.56883),
        (-10.922, 1.7, 1.79504),
        (-17.826, 2.6928, None),
        (145.93, 1.2, 1.60342),  # 10
        (-145.933, d11, None),
        (-37.348, 2.7, 1.79504),
        (-16.086, 1.7, None),
        (-15.768, 1.2, 1.80384),
        (-37.517, 2.3, None),  # 15
        (-14.368, 1.3, 1.79668),
        (-63.175, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-4")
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
