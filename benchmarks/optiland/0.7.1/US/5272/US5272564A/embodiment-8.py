"""Zoom lens, 15 elements, 100 to 299.699 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13, d16, d26
    1: (1.932, 40.516, 20.681, 53.596126),
    2: (40.388, 21.244, 1.498, 53.596154),
    3: (53.206, 1.972, 7.952, 53.593728),
}


def rows(d7, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (100.0, 9.0, 1.49782),  # 1
        (3414.357, 14.113, None),
        (81.2, 3.0, 1.80454),
        (53.4, 12.3, 1.49782),
        (758.5, 2.471, None),  # 5
        (2200.0, 3.0, 1.80454),
        (280.577, d7, None),
        (-900.0, 3.0, 1.67003),
        (-140.0, 2.5, 1.64),
        (43.0, 9.0, None),  # 10
        (-50.0, 2.5, 1.717),
        (63.0, 3.5, 1.86074),
        (-342.025, d13, None),
        (145.0, 5.8, 1.5186),
        (-35.4, 2.8, 1.80384),  # 15
        (-59.773, d16, None),
        (51.2, 5.53, 1.48749),
        (208.001, 0.2, None),
        (55.0, 3.46, 1.4645),
        (342.0, 1.0, None),  # 20
        (138.0, 2.2, 1.80458),
        (69.059, 53.4, None),
        (-27.5, 2.2, 1.67025),
        (-64.469, 0.2, None),
        (120.0, 4.5, 1.58144),  # 25
        (-141.568, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5272564A/embodiment-8")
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
