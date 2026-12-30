"""Zoom lens, 14 elements, 51.64 to 108.44 mm, f/3.65 to 4.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d21, d24
    1: (53.078, 3.2048, 61.775401),
    2: (2.9739, 41.2939, 72.265624),
}


def rows(d9, d21, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (65.1249, 3.0, 1.805),  # 1
        (39.8395, 8.3963, None),
        (84.2402, 3.0, 1.805),
        (42.533, 11.5874, None),
        (-242.2514, 3.0, 1.73059),  # 5
        (103.9802, 4.2821, 1.805),
        (424.1088, 0.1, None),
        (58.903, 5.5391, 1.805),
        (134.3582, d9, None),
        (88.6014, 4.4444, 1.497),  # 10
        (-101.0786, 0.1, None),
        (41.4368, 14.1381, 1.805),
        (-18.9028, 1.4, 1.80463),
        (24.5736, 6.0238, 1.497),
        (-172.5263, 2.7, None),  # 15
        (INF, 2.0, None),
        (-55.2122, 3.8303, 1.64685),
        (-25.1686, 10.9367, 1.74861),
        (57.4286, 1.4218, None),
        (-395.8947, 3.1534, 1.805),  # 20
        (-39.1332, d21, None),
        (-33.6172, 2.0, 1.56475),
        (-115.6218, 6.4529, 1.72422),
        (-38.1345, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606204B2/example-3")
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
print(json.dumps(out))
