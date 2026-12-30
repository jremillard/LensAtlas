"""Zoom lens, 10 elements, 102.58 to 193 mm. Optiland 0.7.1.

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
    1: (4.714, 37.563, 3.119, 105.21697),
    2: (25.789, 16.489, 24.193, 104.980466),
    3: (40.924, 1.353, 39.328, 104.994903),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (105.22, 8.27, 1.6935),  # 1
        (-116.871, 2.56, 1.6727),
        (294.901, d3, None),
        (459.551, 1.58, 1.47069),
        (55.4, 5.29, None),  # 5
        (-49.782, 1.49, 1.56873),
        (68.045, 6.33, 1.6398),
        (-157.932, d8, None),
        (100.383, 1.51, 1.80518),
        (45.145, 8.13, 1.64328),  # 10
        (-90.856, d11, None),
        (51.818, 4.54, 1.6935),
        (127.254, 7.1, None),
        (-283.406, 2.78, 1.59551),
        (53.47, 8.59, None),  # 15
        (361.809, 6.61, 1.6935),
        (-161.703, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4377325A/embodiment-2")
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
