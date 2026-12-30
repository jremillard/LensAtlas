"""Zoom lens, 9 elements, 1 to 2.36 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d18
    1: (1.5274, 1.490249),
    2: (0.4663, 2.098247),
    3: (0.0936, 2.602565),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (5.0189, 0.1563, 1.58913),  # 1
        (-30.565, 0.0035, None),
        (4.7923, 0.059, 1.8061),
        (0.806, 0.3439, None),
        (-9.3508, 0.0521, 1.7865),  # 5
        (2.1211, 0.0778, None),
        (1.4414, 0.158, 1.7618),
        (25.5287, d8, None),
        (3.3349, 0.0858, 1.7725),
        (-6.215, 0.0035, None),  # 10
        (1.1636, 0.1691, 1.5263),
        (7.3634, 0.0035, None),
        (0.6434, 0.0973, 1.51823),
        (1.1888, 0.0913, None),
        (4.9821, 0.1744, 1.84666),  # 15
        (0.6116, 0.1688, None),
        (3.4938, 0.132, 1.54072),
        (-1.2504, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4190323A/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
