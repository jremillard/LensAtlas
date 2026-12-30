"""Zoom lens, 10 elements, 38.786 to 110.514 mm, f/4.1 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d8, d12, d18
    1: (2.0721, 4.0186, 2.2605, 16.1372, 9.759373),
    2: (16.9535, 1.507, 4.7721, 1.2558, 53.832449),
}


def rows(d3, d6, d8, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (45.0891, 3.893, 1.5186),  # 1
        (-41.1675, 1.381, 1.86074),
        (-70.7892, d3, None),
        (-19.0835, 1.356, 1.79668),
        (19.5061, 1.758, 1.86074),  # 5
        (252.3507, d6, None),
        (-70.8049, 1.884, 1.5186),
        (-19.5338, d8, None),
        (INF, 1.884, None),
        (40.7059, 3.014, 1.62041),  # 10
        (-11.9437, 1.256, 1.80518),
        (-24.3877, d12, None),
        (-80.4516, 2.888, 1.80518),
        (-24.1593, 0.628, None),
        (-59.6153, 1.381, 1.84042),  # 15
        (-680.8291, 4.395, None),
        (-15.8286, 1.507, 1.77279),
        (-806.1242, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5666229A/embodiment-14")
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
