"""Zoom lens, 22 elements, 6.73 to 134.591 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.34  # no value depends on it

POSITIONS = {  # d10, d18, d21, d44
    1: (0.802, 46.882, 5.531, 0.01548167),
    2: (31.639, 12.104, 9.472, 0.01478709),
    3: (46.36, 6.107, 0.748, 0.009530247),
}


def rows(d10, d18, d21, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-142.579, 2.127, 1.80518),  # 1
        (174.496, 5.024, None),
        (INF, 6.946, 1.43387),
        (-104.915, 0.098, None),
        (241.507, 6.709, 1.43387),  # 5
        (-180.138, 6.366, None),
        (105.317, 8.067, 1.56907),
        (-257.218, 0.098, None),
        (54.729, 5.269, 1.816),
        (111.186, d10, None),  # 10
        (46.269, 0.655, 1.834),
        (12.04, 5.817, None),
        (-52.555, 0.655, 1.8348),
        (34.693, 1.162, None),
        (21.761, 4.017, 1.84665),  # 15
        (-41.755, 0.565, None),
        (-27.326, 0.655, 1.7725),
        (67.582, d18, None),
        (-23.182, 0.655, 1.755),
        (35.351, 2.029, 1.84665),  # 20
        (INF, d21, None),
        (INF, 1.62, None),
        (144.426, 4.132, 1.55671),
        (-31.731, 0.098, None),
        (130.345, 2.774, 1.58913),  # 25
        (-1773.082, 0.098, None),
        (47.466, 5.801, 1.51824),
        (-30.085, 1.023, 1.804),
        (-419.733, 26.2, None),
        (363.645, 2.078, 1.51824),  # 30
        (-84.47, 0.098, None),
        (38.957, 1.023, 1.8348),
        (16.895, 5.776, 1.51742),
        (-201.143, 3.764, None),
        (-33.666, 1.064, 1.834),  # 35
        (29.213, 5.416, 1.48749),
        (-52.422, 0.098, None),
        (134.87, 2.307, 1.48749),
        (-80.608, 0.098, None),
        (44.455, 6.136, 1.48749),  # 40
        (-31.202, 9.769, None),
        (INF, 33.0, 1.58267),
        (INF, 13.2, 1.51633),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6307683B1/main-lens")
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
