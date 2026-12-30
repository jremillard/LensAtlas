"""Zoom lens, 8 elements, 36.044 to 78.006 mm, f/3.6 to 7.7. Optiland 0.7.1.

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
    1: (10.818, 9.383907),
    2: (4.8699, 27.635523),
    3: (1.5639, 49.591961),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (15.276, 2.55, 1.51454),  # 1
        (41.199, 2.4, None),
        (-18.216, 1.5, 1.84042),
        (20.273, 1.0, None),
        (26.298, 5.9, 1.51835),  # 5
        (-14.175, 0.15, None),
        (25.498, 3.2, 1.49782),
        (-76.411, 2.6326, None),
        (125.408, 1.2, 1.5186),
        (-125.408, d10, None),  # 10
        (-37.346, 2.7, 1.79504),
        (-16.086, 1.7, None),
        (-15.768, 1.2, 1.80384),
        (-37.517, 2.3, None),
        (-14.368, 1.3, 1.79668),  # 15
        (-63.175, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4998808A/example-1")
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
