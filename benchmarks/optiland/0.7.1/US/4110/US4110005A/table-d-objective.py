"""Zoom lens, 14 elements, 0.301 to 2.232 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.015  # no value depends on it

POSITIONS = {  # d7, d12, d14, d26
    1: (0.034, 1.173, 0.019, 0.5364296),
    2: (0.826, 0.224, 0.175, 0.5370307),
    3: (1.117, 0.089, 0.02, 0.5377929),
}


def rows(d7, d12, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (5.279, 0.084, 1.805),  # 1
        (1.67, 0.276, 1.62),
        (INF, 0.004, None),
        (2.339, 0.109, 1.658),
        (4.292, 0.004, None),  # 5
        (1.597, 0.213, 1.658),
        (7.433, d7, None),
        (5.201, 0.038, 1.691),
        (0.439, 0.171, None),
        (-0.749, 0.038, 1.62),  # 10
        (0.638, 0.113, 1.805),
        (13.065, d12, None),
        (-0.727, 0.042, 1.784),
        (-1.845, d14, None),
        (1.173, 0.1, 1.691),  # 15
        (-1.462, 0.038, None),
        (INF, 0.209, 1.517),
        (INF, 0.159, None),
        (1.833, 0.088, 1.744),
        (-2.661, 0.021, None),  # 20
        (0.62, 0.1, 1.744),
        (INF, 0.031, None),
        (-0.826, 0.292, 1.847),
        (0.481, 0.05, None),
        (1.481, 0.196, 1.735),  # 25
        (-0.479, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4110005A/table-d-objective")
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
