"""Zoom lens, 11 elements, 9.75 to 28 mm, f/0.97 to 1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (32.016, 1.8, 0.7282278),
    2: (16.166, 9.344, 0.7283362),
    3: (2.5, 28.025, 0.7281999),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-304.151, 1.2, 1.7725),  # 1
        (48.332, 1.6, None),
        (-87.929, 1.3, 1.7725),
        (29.114, 2.8, 1.84666),
        (211.221, d5, None),  # 5
        (123.068, 2.5, 1.7725),
        (-60.33, 0.1, None),
        (34.183, 1.2, 1.84666),
        (15.079, 5.3, 1.7725),
        (-682.846, d10, None),  # 10
        (INF, 1.5, None),
        (10.848, 5.0, 1.7725),
        (11.423, 2.7, None),
        (-35.38, 1.5, 1.7569),
        (10.433, 2.5, None),  # 15
        (-619.237, 2.1, 1.7725),
        (-16.966, 0.1, None),
        (15.257, 2.9, 1.7725),
        (-40.095, 3.2, None),
        (INF, 4.8, 1.56883),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5009491A/embodiment-20")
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
