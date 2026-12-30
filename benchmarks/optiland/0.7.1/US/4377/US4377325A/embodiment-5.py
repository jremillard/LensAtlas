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
    1: (2.6, 48.162, 24.166, 97.472289),
    2: (27.831, 22.931, 49.397, 97.256744),
    3: (48.533, 2.229, 70.099, 96.972542),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (133.067, 3.0, 1.64769),  # 1
        (65.29, 6.0, 1.6516),
        (562.205, d3, None),
        (-217.465, 2.0, 1.51633),
        (105.496, 4.0, None),  # 5
        (-76.869, 2.0, 1.691),
        (120.854, 4.81, 1.68893),
        (-130.195, d8, None),
        (174.709, 1.92, 1.78472),
        (66.198, 8.0, 1.691),  # 10
        (-115.764, d11, None),
        (34.949, 5.05, 1.63854),
        (88.396, 5.72, None),
        (-336.049, 3.4, 1.56732),
        (35.326, 5.89, None),  # 15
        (267.612, 5.45, 1.62299),
        (-112.548, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-5")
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
