"""Zoom lens, 16 elements, 72.002 to 291.527 mm, f/4.57 to 5.88. Optiland 0.7.1.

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

POSITIONS = {  # d5, d10, d12, d27
    1: (13.8517, 37.6954, 4.3718, 34.794799),
    2: (32.839, 24.1295, 9.0857, 36.366389),
    3: (39.1786, 3.5589, 10.1331, 63.77181),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (70.5729, 4.9391, 1.618),  # 1
        (242.2515, 0.1, None),
        (68.5288, 2.0, 1.79504),
        (43.5194, 8.9614, 1.437),
        (-923.9102, d5, None),  # 5
        (-119.3859, 1.1, 1.7725),
        (19.584, 4.5214, 2.00069),
        (57.0529, 2.2358, None),
        (-62.2506, 1.1, 1.816),
        (66.2517, d10, None),  # 10
        (104.7514, 3.255, 1.603),
        (-65.167, d12, None),
        (28.7674, 4.3441, 1.48749),
        (-817.1365, 0.1, None),
        (30.7933, 4.3322, 1.603),  # 15
        (-102.2912, 2.742, 1.90265),
        (17.4949, 5.2255, 1.48749),
        (152.5309, 2.0, None),
        (-175.9456, 0.9, 1.6968),
        (19.0887, 2.3208, 1.90265),  # 20
        (34.3897, 14.7792, None),
        (INF, 1.0, None),
        (46.0024, 2.2529, 1.834),
        (-262.6865, 10.3211, None),
        (35.8678, 5.0669, 1.60342),  # 25
        (-34.3672, 1.0, 1.883),
        (31.8293, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9759898B2/example-3")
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
