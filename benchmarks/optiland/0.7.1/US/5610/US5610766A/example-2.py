"""Zoom lens, 16 elements, 29.484 to 103.726 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d25, d31
    1: (1.0, 17.853, 14.724, 4.692, 37.03541),
    2: (12.076, 8.824, 6.053, 12.897, 47.229481),
    3: (25.957, 1.5, 1.0, 15.746, 59.560032),
}


def rows(d5, d14, d21, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (126.7596, 1.6, 1.84666),  # 1
        (59.9852, 5.8, 1.60311),
        (-347.2283, 0.15, None),
        (45.274, 3.9, 1.48749),
        (156.901, d5, None),  # 5
        (120.92, 1.4, 1.7725),
        (18.721, 4.0242, None),
        (3047.8572, 2.6461, 1.80518),
        (-37.0378, 1.3, 1.804),
        (228.3308, 1.95, None),  # 10
        (-33.7906, 1.2, 1.6968),
        (65.9533, 0.15, None),
        (43.6355, 1.8, 1.80518),
        (-501.3406, d14, None),
        (INF, 0.8, None),  # 15
        (90.9139, 1.7377, 1.7725),
        (-85.1481, 0.15, None),
        (41.4589, 2.0872, 1.60311),
        (-4112.6141, 1.6096, None),
        (-35.8521, 1.2, 1.84666),  # 20
        (-150.4069, d21, None),
        (105.1716, 2.933, 1.6516),
        (-58.0262, 0.15, None),
        (26.8682, 4.1072, 1.84666),
        (22.0074, d25, None),  # 25
        (-210.2986, 2.6654, 1.48749),
        (-38.0554, 0.15, None),
        (254.169, 2.3166, 1.60311),
        (-104.053, 5.1336, None),
        (-23.325, 1.5, 1.84666),  # 30
        (-33.9547, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5610766A/example-2")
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
