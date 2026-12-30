"""Zoom lens, 17 elements, 28.8 to 146 mm, f/4.1 to 5.7. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d21, d25, d31
    1: (0.7417, 23.4631, 1.9772, 12.1598, 39.918578),
    2: (4.8413, 19.4813, 3.1084, 10.3333, 43.510341),
    3: (12.4422, 13.6422, 5.5748, 7.3395, 49.909365),
    4: (19.2972, 9.3221, 7.6181, 5.2374, 57.317746),
    5: (25.9537, 4.8258, 10.2655, 3.368, 69.012487),
    6: (29.1036, 1.6972, 12.0567, 2.0924, 85.751206),
}


def rows(d5, d14, d21, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (243.846, 1.9, 1.86074),  # 1
        (64.913, 7.9, 1.6172),
        (-966.969, 0.1, None),
        (48.137, 5.4, 1.72),
        (160.443, d5, None),  # 5
        (53.009, 1.2, 1.78797),
        (16.902, 7.8, None),
        (-67.538, 1.1, 1.78797),
        (28.182, 2.3, 1.86074),
        (51.522, 2.3, None),  # 10
        (31.688, 4.0, 1.78472),
        (-80.446, 1.0, None),
        (-39.394, 1.0, 1.77279),
        (73.669, d14, None),
        (121.643, 3.6, 1.48749),  # 15
        (-61.082, 0.1, None),
        (58.219, 4.0, 1.48749),
        (-244.932, 2.2, None),
        (30.508, 1.3, 1.80458),
        (16.141, 8.0, 1.6228),  # 20
        (-213.435, d21, None),
        (-66.796, 1.2, 1.79668),
        (30.075, 1.2, None),
        (30.186, 2.8, 1.86074),
        (56.097, d25, None),  # 25
        (178.339, 6.8, 1.48749),
        (-24.41, 0.1, None),
        (47.492, 4.8, 1.5168),
        (-65.021, 2.2, None),
        (-26.793, 2.0, 1.90265),  # 30
        (-233.439, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4963006A/table-4")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
