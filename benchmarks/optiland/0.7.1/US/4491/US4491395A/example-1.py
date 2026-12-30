"""Zoom lens, 17 elements, 12.377 to 81.5 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it

POSITIONS = {  # d7, d12, d14, d34
    1: (1.628, 34.51, 1.483, 6.553292),
    2: (24.851, 7.869, 4.901, 6.559647),
    3: (32.964, 3.431, 1.225, 6.510991),
}


def rows(d7, d12, d14, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (INF, 1.5, 1.80518),  # 1
        (54.0, 9.14, 1.6516),
        (-392.892, 0.1, None),
        (83.29, 4.5, 1.72916),
        (396.508, 0.1, None),  # 5
        (60.0, 5.33, 1.834),
        (250.634, d7, None),
        (191.595, 1.3, 1.734),
        (18.33, 6.18, None),
        (-29.92, 1.17, 1.72916),  # 10
        (17.416, 4.76, 1.80518),
        (138.0, d12, None),
        (-25.647, 1.2, 1.618),
        (-792.0, d14, None),
        (-234.0, 3.78, 1.48749),  # 15
        (-25.702, 0.1, None),
        (55.71, 4.02, 1.618),
        (-62.439, 1.0, None),
        (INF, 8.0, 1.55963),
        (109.125, 4.5, None),  # 20
        (42.36, 3.16, 1.7725),
        (2824.529, 0.1, None),
        (17.279, 4.87, 1.64),
        (147.16, 2.06, None),
        (-189.0, 1.2, 1.84666),  # 25
        (21.5, 10.4, None),
        (48.0, 1.2, 1.80518),
        (13.703, 4.13, None),
        (21823.107, 2.61, 1.51633),
        (-33.0, 0.1, None),  # 30
        (21.776, 4.41, 1.60342),
        (-37.468, 3.5, None),
        (INF, 5.5, 1.51633),
        (INF, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4491395A/example-1")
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
