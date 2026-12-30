"""Zoom lens, 12 elements, 38.8 to 75.68 mm, f/4.3 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d17, d23
    1: (2.1349, 4.7612, 3.1959, 15.1723, 9.517798),
    2: (10.393, 3.5057, 4.4513, 6.4633, 33.720276),
}


def rows(d5, d11, d13, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (-136.6894, 1.5, 1.80384),  # 1
        (39.0402, 3.51, 1.56384),
        (-80.2574, 0.13, None),
        (42.4571, 3.01, 1.6228),
        (-147.2072, d5, None),  # 5
        (-32.7823, 1.26, 1.77279),
        (28.5446, 1.0, None),
        (18.8958, 2.76, 1.78472),
        (-251.4186, 1.0, None),
        (-26.8968, 1.26, 1.79668),  # 10
        (129.1609, d11, None),
        (2360.3996, 1.88, 1.53996),
        (-20.5975, d13, None),
        (INF, 1.51, None),
        (21.9826, 3.27, 1.53996),  # 15
        (-13.3086, 1.26, 1.80518),
        (-36.5419, d17, None),
        (-71.7851, 2.89, 1.80518),
        (-20.7264, 0.38, None),
        (-37.6538, 1.26, 1.84042),  # 20
        (-504.2084, 4.4, None),
        (-12.4513, 1.51, 1.77279),
        (-53.6689, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-21")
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
print(json.dumps(out))
