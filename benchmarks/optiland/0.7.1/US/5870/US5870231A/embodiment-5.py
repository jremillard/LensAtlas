"""Zoom lens, 12 elements, 9.184 to 71.664 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 40.2665, 5.6148, 8.310531),
    2: (24.314, 17.4506, 2.2756, 11.654081),
    3: (40.2665, 1.5, 5.1709, 8.752545),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (76.0219, 2.0, 1.81264),  # 1
        (46.9449, 6.4925, 1.57098),
        (6147.6174, 0.1, None),
        (38.1539, 4.6362, 1.57098),
        (89.2921, d5, None),  # 5
        (122.7242, 1.2, 1.60548),
        (11.1739, 6.4347, None),
        (-25.8509, 1.2, 1.60548),
        (60.8049, 0.15, None),
        (25.0389, 2.5005, 1.84281),  # 10
        (73.3906, d11, None),
        (INF, 1.0, None),
        (41.5393, 2.5, 1.6052),
        (-23.1523, 4.3883, None),
        (-14.2694, 1.5, 1.67158),  # 15
        (-272.406, 0.15, None),
        (21.9464, 5.7191, 1.6052),
        (16340.0003, d18, None),
        (264.4363, 5.9598, 1.6052),
        (-20.9687, 0.1904, None),  # 20
        (25.7396, 2.5, 1.6052),
        (-76.4829, 1.4358, None),
        (-17.3352, 2.0, 1.67158),
        (-98.2036, 2.0, None),
        (INF, 5.0, 1.51825),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5870231A/embodiment-5")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
