"""Zoom lens for a compact camera, 10 elements, 38.7878 to 110.515 mm, f/4.3 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d13, d19
    1: (2.0721, 4.6465, 2.2605, 15.3209, 9.8656),
    2: (16.1372, 1.507, 5.4, 1.2558, 50.5415),
}


def rows(d4, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (29.9937, 1.507, 1.80518),  # 1
        (19.792, 0.628, None),
        (19.4934, 4.144, 1.5168),
        (-172.1624, d4, None),
        (-19.5053, 1.256, 1.79668),  # 5
        (17.5758, 1.758, 1.86074),
        (114.1474, d7, None),
        (-105.8093, 1.884, 1.5186),
        (-19.5673, d9, None),
        (INF, 1.884, None),  # 10
        (35.8829, 3.014, 1.58913),
        (-12.3374, 1.256, 1.80518),
        (-24.2023, d13, None),
        (-94.6287, 2.888, 1.80518),
        (-24.2511, 0.628, None),  # 15
        (-64.1029, 1.381, 1.84042),
        (668.0727, 4.395, None),
        (-15.3384, 1.507, 1.77279),
        (-561.08, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-15")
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
print(json.dumps(out))
