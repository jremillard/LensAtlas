"""Zoom lens, 11 elements, 39 to 153.976 mm, f/4.52 to 10.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21
    1: (2.1456, 4.811, 2.7619, 16.6231, 7.949347),
    2: (12.6276, 3.0745, 4.4984, 9.0536, 27.42146),
    3: (24.8463, 1.8932, 5.6796, 2.0194, 60.98515),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (50.4858, 4.291, 1.48749),  # 1
        (-43.9036, 1.388, 1.84666),
        (-73.8093, d3, None),
        (-30.1948, 1.01, 1.835),
        (21.5336, 1.01, None),  # 5
        (19.0199, 2.903, 1.7552),
        (-35.1365, 0.631, None),
        (-20.7615, 1.01, 1.835),
        (-296.1808, d9, None),
        (1262.136, 2.019, 1.48749),  # 10
        (-19.6222, d11, None),
        (INF, 2.272, None),
        (24.9633, 4.418, 1.48749),
        (-12.6995, 1.262, 1.84666),
        (-23.8723, d15, None),  # 15
        (-67.4387, 3.408, 1.84666),
        (-21.6935, 1.262, None),
        (-27.3777, 1.262, 1.8155),
        (-156.2222, 4.488, None),
        (-14.2729, 1.515, 1.7725),  # 20
        (-91.7073, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5630181A/embodiment-5")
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
