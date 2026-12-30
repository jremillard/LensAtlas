"""Endoscope objective with zoom, 7 elements, 1.35 to 2.04 mm, f/6.4 to 11.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.067  # no value depends on it

POSITIONS = {  # d11, d13, d21
    1: (0.2, 1.59, 0.022),
    2: (1.54, 0.25, 0.0195),
}


def rows(d11, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.3, 1.883),  # 1
        (0.7564, 0.5, None),
        (INF, 0.4, 1.52287),
        (INF, 0.03, None),
        (INF, 0.62, 1.514),  # 5
        (INF, 0.05, None),
        (16.9172, 0.6, 1.51633),
        (-1.5139, 0.05, None),
        (5.5489, 0.5, 1.51633),
        (-2.7205, 0.05, None),  # 10
        (INF, d11, None),
        (-6.239, 0.25, 1.883),
        (2.6147, d13, None),
        (6.1306, 1.1, 1.72916),
        (-1.5473, 0.25, 1.84666),  # 15
        (-3.6654, 0.05, None),
        (6.0286, 0.6288, 1.51633),
        (INF, 2.9631, None),
        (INF, 1.5, 1.51633),
        (INF, 1.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6252723B1/embodiment-11")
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
