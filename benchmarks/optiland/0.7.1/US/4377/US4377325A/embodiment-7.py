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
    1: (3.249, 47.493, 24.121, 97.47415),
    2: (28.48, 22.262, 49.352, 97.258112),
    3: (49.182, 1.56, 70.054, 96.973421),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (132.817, 3.0, 1.64769),  # 1
        (65.29, 6.0, 1.6516),
        (557.645, d3, None),
        (-229.584, 2.0, 1.56873),
        (110.963, 4.0, None),  # 5
        (-73.683, 2.0, 1.755),
        (434.45, 5.0, 1.7552),
        (-112.23, d8, None),
        (176.246, 1.92, 1.78472),
        (65.907, 8.0, 1.6935),  # 10
        (-116.042, d11, None),
        (36.32, 5.05, 1.63854),
        (108.169, 5.72, None),
        (-243.74, 3.4, 1.56732),
        (36.744, 5.89, None),  # 15
        (1812.39, 5.45, 1.62299),
        (-90.179, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-7")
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
