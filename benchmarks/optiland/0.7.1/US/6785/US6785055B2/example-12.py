"""Zoom lens, 16 elements, 32.509 to 44.005 mm, f/2.5 to 2.33. Optiland 0.7.1.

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

POSITIONS = {  # d8, d11, d13, d18, d22, d36
    1: (4.4, 1.0, 25.8, 9.85, 19.7, 0.597),
    2: (5.802, 6.215, 19.182, 19.35, 10.2, 0.594),
    3: (8.265, 12.04, 10.896, 27.65, 1.9, 0.589),
}


def rows(d8, d11, d13, d18, d22, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (307.028, 2.6, 1.5168),  # 1
        (37.837, 7.0, None),
        (644.841, 5.8, 1.713),
        (-61.528, 0.218, None),
        (111.915, 2.0, 1.62041),  # 5
        (33.953, 12.5, None),
        (-24.243, 1.8, 1.5168),
        (-77.516, d8, None),
        (-56.566, 1.9, 1.71736),
        (142.293, 9.2, 1.7725),  # 10
        (-36.032, d11, None),
        (50.807, 7.5, 1.4931),
        (-126.893, d13, None),
        (-56.864, 1.5, 1.48749),
        (32.311, 2.0, None),  # 15
        (38.04, 3.5, 1.7552),
        (122.104, 0.65, None),
        (INF, d18, None),
        (213.814, 1.6, 1.834),
        (84.16, 1.0, None),  # 20
        (63.286, 4.8, 1.4931),
        (-170.997, d22, None),
        (129.915, 7.0, 1.4931),
        (-44.651, 1.7, None),
        (-46.154, 2.0, 1.834),  # 25
        (67.991, 5.7, None),
        (-186.413, 3.5, 1.4931),
        (-65.463, 0.3, None),
        (140.187, 6.8, 1.4931),
        (-59.074, 0.2, None),  # 30
        (50.117, 6.5, 1.4931),
        (INF, 26.104, None),
        (INF, 25.0, 1.5168),
        (INF, 5.0, None),
        (INF, 3.0, 1.50847),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785055B2/example-12")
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
