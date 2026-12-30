"""Zoom lens, 15 elements, 87 to 250 mm, f/5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d12, d15, d27
    1: (2.46, 44.4, 15.49, 57.363946),
    2: (32.07, 27.39, 2.89, 57.359665),
    3: (47.85, 1.34, 13.16, 57.350448),
}


def rows(d5, d12, d15, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (168.255, 6.25, 1.48749),  # 1
        (-281.979, 0.58, None),
        (118.717, 5.78, 1.62041),
        (-221.405, 2.4, 1.78472),
        (660.538, d5, None),  # 5
        (-1282.312, 1.7, 1.56873),
        (76.677, 1.5, None),
        (724.782, 4.0, 1.7618),
        (-51.197, 1.5, 1.62299),
        (68.079, 4.5, None),  # 10
        (-46.316, 1.7, 1.56384),
        (-362.073, d12, None),
        (169.497, 5.5, 1.618),
        (-35.277, 1.5, 1.72342),
        (-89.281, d15, None),  # 15
        (38.913, 5.67, 1.49831),
        (-1163.867, 0.6, None),
        (32.727, 8.61, 1.54739),
        (-115.565, 0.93, None),
        (-107.421, 2.52, 1.8061),  # 20
        (26.47, 39.0, None),
        (101.95, 7.17, 1.59551),
        (-38.878, 0.99, None),
        (-36.391, 2.05, 1.72),
        (68.425, 7.5, None),  # 25
        (73.111, 5.61, 1.55671),
        (-107.04, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025167A/embodiment-3")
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
