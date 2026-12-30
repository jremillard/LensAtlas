"""Zoom lens, 11 elements, 39 to 154.475 mm, f/4.54 to 11. Optiland 0.7.1.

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
    1: (1.515, 4.3642, 2.5795, 16.5814, 7.958478),
    2: (12.8299, 2.6094, 4.3343, 9.013, 27.96386),
    3: (19.7905, 2.034, 4.9097, 4.8237, 46.76088),
    4: (25.6744, 1.8937, 5.05, 1.6412, 64.92697),
}


def rows(d3, d9, d11, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (55.0718, 4.292, 1.48749),  # 1
        (-41.5924, 1.389, 1.84666),
        (-70.1285, d3, None),
        (-37.8468, 1.01, 1.80411),
        (24.5915, 1.01, None),  # 5
        (18.9446, 2.651, 1.80458),
        (-124.5855, 0.758, None),
        (-21.4527, 1.01, 1.80411),
        (3981.5402, d9, None),
        (-402.4306, 2.02, 1.5168),  # 10
        (-18.7015, d11, None),
        (INF, 1.136, None),
        (23.7524, 4.166, 1.48749),
        (-12.0033, 1.263, 1.84666),
        (-22.7267, d15, None),  # 15
        (-54.499, 3.409, 1.84666),
        (-18.7464, 1.199, None),
        (-21.7131, 1.263, 1.84042),
        (-91.7206, 4.482, None),
        (-13.4814, 1.515, 1.80411),  # 20
        (-46.4045, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5630181A/embodiment-6")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
