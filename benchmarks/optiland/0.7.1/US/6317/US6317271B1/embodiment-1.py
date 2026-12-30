"""Zoom lens, 14 elements, 45.3 to 88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d21, d27
    1: (37.153, 6.753, 12.25, 42.312391),
    2: (8.415, 14.109, 4.894, 49.667233),
    3: (1.2, 17.703, 1.3, 53.260032),
}


def rows(d8, d15, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (174.921, 2.977, 1.68893),  # 1
        (-2900.666, 0.2, None),
        (194.588, 1.5, 1.60311),
        (36.543, 8.407, None),
        (-125.53, 1.5, 1.60311),  # 5
        (87.284, 0.2, None),
        (60.66, 3.436, 1.80518),
        (143.093, d8, None),
        (69.915, 4.97, 1.6968),
        (-121.83, 0.2, None),  # 10
        (48.508, 6.715, 1.48749),
        (-66.356, 1.5, 1.84666),
        (100.678, 0.2, None),
        (49.433, 3.752, 1.7725),
        (241.022, d15, None),  # 15
        (INF, 2.173, None),
        (-73.514, 2.473, 1.80518),
        (-40.426, 1.5, 1.48749),
        (33.1, 3.125, None),
        (-64.396, 1.5, 1.48749),  # 20
        (556.546, d21, None),
        (79.309, 5.004, 1.618),
        (-40.67, 0.2, None),
        (103.712, 3.554, 1.618),
        (-92.239, 2.946, None),  # 25
        (-35.287, 1.5, 1.66446),
        (-154.669, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317271B1/embodiment-1")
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
