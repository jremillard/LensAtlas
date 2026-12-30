"""Zoom lens, 9 elements, 24.6999 to 46.9997 mm, f/4 to 7.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (12.8, 6.3472),
    2: (7.0459, 19.8374),
    3: (3.5228, 35.5542),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (35.172, 1.4, 1.5186),  # 1
        (11.972, 10.0, None),
        (101.444, 2.0, 1.56384),
        (125.222, 0.45, None),
        (15.51, 3.0, 1.60717),  # 5
        (-121.711, 1.5, None),
        (-17.264, 3.3, 1.79631),
        (11.63, 4.58, 1.5186),
        (-17.516, 0.2, None),
        (36.151, 2.81, 1.5168),  # 10
        (-16.33, d11, None),
        (-48.833, 3.0, 1.54814),
        (-21.554, 0.5, None),
        (-133.247, 0.8, 1.713),
        (92.156, 6.3, None),  # 15
        (-12.127, 1.0, 1.713),
        (-42.017, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353163A/embodiment-13")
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
