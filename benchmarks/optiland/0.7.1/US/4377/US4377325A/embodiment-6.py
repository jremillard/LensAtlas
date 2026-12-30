"""Zoom lens, 10 elements, 102.69 to 193.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (1.255, 48.139, 24.332, 97.479512),
    2: (26.486, 22.908, 49.563, 97.263798),
    3: (47.188, 2.206, 70.265, 96.979389),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (112.279, 3.0, 1.64769),  # 1
        (65.37, 6.0, 1.6516),
        (310.971, d3, None),
        (-303.957, 2.0, 1.51633),
        (95.796, 4.0, None),  # 5
        (-72.999, 2.0, 1.691),
        (120.852, 4.81, 1.68893),
        (-123.895, d8, None),
        (173.609, 1.92, 1.78472),
        (59.603, 8.0, 1.691),  # 10
        (-113.364, d11, None),
        (32.184, 5.05, 1.63854),
        (62.499, 5.72, None),
        (-2741.179, 3.4, 1.56732),
        (32.061, 5.89, None),  # 15
        (87.089, 5.45, 1.61484),
        (-270.876, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-6")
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
