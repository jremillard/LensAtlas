"""Zoom lens, 11 elements, 100 to 172.6 mm, f/4.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d20
    1: (47.839, 33.603, 133.544535),
    2: (22.901, 21.053, 164.907073),
    3: (6.256, 12.458, 201.718523),
}


def rows(d8, d11, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (265.468, 10.57, 1.62041),  # 1
        (973.382, 0.35, None),
        (238.972, 4.78, 1.7859),
        (57.916, 23.33, None),
        (-445.499, 4.42, 1.7725),  # 5
        (103.975, 7.79, None),
        (98.234, 13.03, 1.80518),
        (707.914, d8, None),
        (229.322, 11.52, 1.6779),
        (-87.599, 4.8, 1.7552),  # 10
        (-276.972, d11, None),
        (61.624, 17.26, 1.72916),
        (275.839, 12.78, None),
        (-163.992, 3.54, 1.62041),
        (73.588, 1.93, None),  # 15
        (237.758, 4.09, 1.834),
        (50.492, 11.29, 1.48749),
        (-67.216, 0.18, None),
        (88.401, 14.16, 1.72916),
        (123.0, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4735493A/example-1")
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
