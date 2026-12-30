"""Zoom lens, 13 elements, 69.9965 to 89.9962 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d24
    1: (2.0227, 40.1206),
    2: (1.474, 48.7849),
    3: (1.0473, 57.4479),
}


def rows(d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (52.62, 1.5, 1.79668),  # 1
        (12.324, 2.8, None),
        (17.714, 4.8, 1.67163),
        (-173.449, 2.5, None),
        (-20.925, 4.2, 1.79668),  # 5
        (-27.098, 1.3, None),
        (59.63, 1.0, 1.79631),
        (8.97, 5.2, 1.58267),
        (-58.411, 1.2, None),
        (47.49, 4.6, 1.51823),  # 10
        (-9.869, 2.0, 1.80518),
        (-13.745, 2.18, None),
        (-21.772, 1.2, 1.51823),
        (-18.012, d14, None),
        (-56.933, 3.3, 1.57501),  # 15
        (-14.612, 1.4, None),
        (-14.509, 2.3, 1.6172),
        (2309.522, 4.4, None),
        (-11.194, 1.0, 1.62374),
        (-36.683, 1.8, None),  # 20
        (36.088, 2.5, 1.58144),
        (-25.039, 0.3, None),
        (-27.469, 1.0, 1.7481),
        (39.665, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5082360A/embodiment-4-with-converter")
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
