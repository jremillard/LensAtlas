"""Zoom lens, 18 elements, 72 to 390 mm, f/4.54 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d27, d30
    1: (2.0, 28.7, 15.94, 29.04, 30.005, 55.725847),
    2: (47.946, 17.52, 29.759, 8.875, 22.265, 80.989559),
    3: (67.0, 3.0, 42.88, 2.0, 23.642, 87.888975),
}


def rows(d5, d13, d18, d21, d27, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (218.093, 1.8, 1.883),  # 1
        (94.341, 10.098, 1.49782),
        (-579.376, 0.1, None),
        (90.32, 9.392, 1.49782),
        (-1839.35, d5, None),  # 5
        (-1407.394, 4.344, 1.80518),
        (-80.39, 2.0, 1.59319),
        (128.565, 4.528, None),
        (-287.557, 1.9, 1.83481),
        (40.64, 3.951, 1.84666),  # 10
        (116.253, 5.759, None),
        (-69.042, 1.8, 1.83481),
        (177.936, d13, None),
        (102.836, 4.827, 1.64),
        (-70.986, 0.1, None),  # 15
        (85.954, 5.583, 1.58913),
        (-58.889, 2.0, 1.84666),
        (-910.681, d18, None),
        (-57.57, 1.8, 1.788),
        (50.018, 3.583, 1.84666),  # 20
        (-2308.874, d21, None),
        (INF, 2.0, None),
        (1105.472, 3.337, 1.71999),
        (-60.251, 0.1, None),
        (53.693, 5.265, 1.48749),  # 25
        (-61.018, 2.0, 1.84666),
        (-839.528, d27, None),
        (43.363, 5.139, 1.72825),
        (-106.243, 1.5, 1.883),
        (33.8, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459207B2/example-2")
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
