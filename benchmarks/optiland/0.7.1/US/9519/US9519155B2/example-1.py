"""Zoom lens, 18 elements, 95 to 226.6 mm, f/4.68 to 4.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d11, d14, d31
    1: (1.6, 61.4, 11.8, 50.782821),
    2: (46.7, 2.5, 25.7, 50.715973),
    3: (68.9, 3.4, 2.7, 50.607132),
}


def rows(d5, d11, d14, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (134.56, 1.8, 1.80518),  # 1
        (101.277, 7.0, 1.49782),
        (546.812, 1.0, None),
        (77.194, 4.0, 1.49782),
        (124.044, d5, None),  # 5
        (40.981, 5.0, 1.78472),
        (59.996, 1.5, 1.883),
        (36.961, 6.7, None),
        (-131.117, 3.4, 1.80518),
        (-53.784, 1.5, 1.883),  # 10
        (197.416, d11, None),
        (-172.226, 3.0, 1.7552),
        (-80.0, 2.0, 1.72),
        (-364.448, d14, None),
        (INF, 3.0, None),  # 15
        (-636.174, 4.0, 1.49782),
        (-57.515, 0.3, None),
        (84.998, 6.0, 1.48749),
        (-47.705, 2.0, 1.7495),
        (-289.998, 25.9, None),  # 20
        (70.499, 4.6, 1.49782),
        (-117.909, 25.9, None),
        (-188.78, 3.5, 1.72825),
        (-111.267, 1.5, 1.788),
        (46.602, 5.0, None),  # 25
        (-119.084, 2.0, 1.51823),
        (-220.0, 5.0, None),
        (-30.419, 3.0, 1.5168),
        (-48.713, 0.2, None),
        (228.879, 5.0, 1.744),  # 30
        (-64.531, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9519155B2/example-1")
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
