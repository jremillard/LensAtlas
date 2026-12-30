"""Endoscope zoom objective, 9 elements, 1.12 to 1.49 mm, f/6.8 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.056  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (13.0, 1.278, 0.285),
    2: (2.08, 0.323, 1.24),
}


def rows(d5, d13):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.38, 1.883),  # 1
        (1.954, 0.456, None),
        (-2.088, 0.285, 1.7725),
        (-13.434, 0.57, 1.84666),
        (-2.523, d5, None),  # 5
        (INF, 0.076, None),
        (2.348, 0.57, 1.883),
        (4.849, 0.076, None),
        (-3.303, 0.475, 1.883),
        (-1.415, 0.235, None),  # 10
        (-5.113, 0.285, 1.84666),
        (1.197, 0.539, 1.7725),
        (-3.003, d13, None),
        (-1.173, 0.38, 1.816),
        (-1.566, 0.048, None),  # 15
        (2.477, 0.57, 1.84666),
        (4.201, 0.5, None),
        (INF, 0.84, 1.51407),
        (INF, 0.283, 1.51),
        (INF, 0.065, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10036883B2/example-6")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
