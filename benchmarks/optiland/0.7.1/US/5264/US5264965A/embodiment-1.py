"""Zoom lens, 13 elements, 35.7 to 101.6 mm, f/4.1 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d11, d16, d22, d24
    1: (39.76, 3.15, 7.24, 1.0, 38.814347),
    2: (23.2, 4.37, 6.02, 9.46, 38.808961),
    3: (3.9, 7.99, 2.4, 37.12, 38.805285),
}


def rows(d6, d11, d16, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (36.459, 1.4, 1.7725),  # 1
        (20.986, 8.46, None),
        (-177.766, 1.2, 1.7725),
        (44.415, 0.1, None),
        (32.777, 4.12, 1.84666),  # 5
        (86.558, d6, None),
        (34.245, 4.41, 1.618),
        (-61.976, 0.1, None),
        (28.312, 5.57, 1.62041),
        (-28.498, 1.1, 1.76182),  # 10
        (67.769, d11, None),
        (208.719, 3.67, 1.76182),
        (-15.338, 1.1, 1.7859),
        (48.907, 1.19, None),
        (-60.315, 1.1, 1.834),  # 15
        (57.317, d16, None),
        (-69.892, 3.67, 1.48749),
        (-18.193, 0.1, None),
        (37.199, 3.82, 1.51454),
        (-87.198, 2.38, None),  # 20
        (-22.549, 1.2, 1.7859),
        (-42.365, d22, None),
        (-1000.0, 1.5, 1.76182),
        (783.827, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5264965A/embodiment-1")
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
