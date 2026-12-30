"""Zoom lens, 16 elements, 200 to 400 mm, f/4. Optiland 0.7.1.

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

POSITIONS = {  # d14, d20, d27
    1: (10.3275, 106.50741, 215.299744),
    2: (25.82401, 43.77857, 262.532162),
    3: (10.51197, 15.17606, 306.446816),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (255.6537, 5.6, 1.86994),  # 1
        (126.3852, 19.6, 1.593189),
        (2784.8019, 111.47385, None),
        (386.5664, 5.6, 1.90265),
        (193.1585, 15.6, 1.49782),  # 5
        (-615.7456, 0.7, None),
        (194.4847, 13.3, 1.49782),
        (-533.1285, 33.28333, None),
        (816.4898, 4.4, 1.622801),
        (59.761, 7.0, 1.80384),  # 10
        (92.4724, 12.0, None),
        (-99.5035, 4.4, 1.620409),
        (160.9973, 8.9, 1.805182),
        (-1340.1601, d14, None),
        (INF, 7.1, None),  # 15
        (-173.853, 4.4, 1.6172),
        (-733.3478, 4.4, None),
        (-420.9292, 13.3, 1.804109),
        (-56.6412, 3.6, 1.622801),
        (176.8655, d20, None),  # 20
        (715.3496, 18.0, 1.603001),
        (-53.8376, 4.0, 1.86994),
        (-236.939, 2.0, None),
        (815.8506, 13.0, 1.49782),
        (-95.1784, 0.5, None),  # 25
        (543.7465, 8.0, 1.58144),
        (-445.7085, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687026A/embodiment-6")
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
