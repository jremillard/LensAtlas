"""Zoom lens, 20 elements, 72 to 194 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d27, d34, d38
    1: (1.0, 52.118, 10.299, 1.828, 3.007, 55.575865),
    2: (33.957, 19.16, 8.535, 3.592, 2.692, 55.893669),
    3: (52.118, 1.0, 10.299, 1.828, 2.045, 56.53845),
}


def rows(d5, d13, d22, d27, d34, d38):
    """Surfaces 1 to 38: radius, thickness, index."""
    return [
        (155.85, 2.0, 1.95375),  # 1
        (89.92, 8.727, 1.49782),
        (-1558.5, 0.1, None),
        (89.949, 7.821, 1.48749),
        (72460.848, d5, None),  # 5
        (98.702, 1.8, 1.8485),
        (36.872, 8.296, None),
        (-73.51, 1.8, 1.49782),
        (155.478, 0.1, None),
        (59.278, 6.93, 1.84666),  # 10
        (-120.924, 4.232, None),
        (-75.16, 1.8, 2.001),
        (343.766, d13, None),
        (185.675, 4.222, 1.8485),
        (-140.064, 0.4, None),  # 15
        (55.13, 3.823, 1.90265),
        (125.48, 3.009, None),
        (INF, 2.882, None),
        (-125.43, 1.8, 1.6727),
        (51.413, 2.056, None),  # 20
        (118.685, 2.347, 1.788),
        (247.284, d22, None),
        (53.923, 7.185, 1.713),
        (-166.523, 0.1, None),
        (38.822, 1.8, 1.74077),  # 25
        (20.34, 7.703, 1.49782),
        (194.476, d27, None),
        (504.17, 1.8, 1.7495),
        (37.089, 4.363, None),
        (246.883, 1.2, 1.834),  # 30
        (59.359, 1.026, None),
        (246.628, 1.2, 1.66755),
        (25.982, 3.158, 1.84666),
        (52.993, d34, None),
        (90.879, 3.667, 1.49782),  # 35
        (-86.341, 14.995, None),
        (80.158, 3.147, 1.84666),
        (359.653, d38, None),  # 38
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11378789B2/example-9")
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
