"""Projection zoom lens, 12 elements in five groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (13.567, 15.678, 0.21, 0.2, 1.0),
    2: (7.962, 13.76, 3.281, 3.576, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (79.997, 4.758, 1.6879),  # 1
        (-4583.001, 0.353, None),
        (60.664, 1.8, 1.5382),
        (22.373, 8.82, None),
        (-67.588, 1.8, 1.6376),  # 5
        (31.666, d6, None),
        (-144.43, 7.0, 1.6885),
        (-46.511, 0.17, None),
        (40.133, 4.371, 1.7346),
        (-800.197, d10, None),  # 10
        (INF, 0.17, None),
        (35.664, 3.542, 1.5362),
        (-24.865, 1.737, 1.5775),
        (-49.067, d14, None),
        (295.347, 1.931, 1.7544),  # 15
        (22.836, 5.871, None),
        (-13.832, 1.543, 1.7529),
        (57.817, 7.371, 1.5779),
        (-18.979, 0.17, None),
        (173.897, 5.237, 1.744),  # 20
        (-41.247, d21, None),
        (42.322, 5.064, 1.744),
        (-610.59, 4.028, None),
        (INF, 23.0, 1.5168),
        (INF, 4.0, None),  # 25
        (INF, 0.5, 1.523014),
        (INF, 1.0, None),
        (INF, 2.2, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7440194B1/example-3")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
