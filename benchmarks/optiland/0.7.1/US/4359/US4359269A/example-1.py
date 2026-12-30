"""Zoom copying lens, F/5.7, 245.3 to 256 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14, d18
    1: (450.024, 3.0, 3.0, 449.973),
    2: (535.263, 17.997, 17.997, 334.741),
    3: (350.71, 14.174, 14.174, 526.94),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (107.969, 4.0, 1.51633),  # 1
        (54.495, 7.07, None),
        (54.739, 8.0, 1.51823),
        (80.535, d4, None),
        (51.496, 9.1, 1.6968),  # 5
        (114.028, 9.36, 1.60342),
        (40.394, 5.0, None),
        (65.366, 4.5, 1.6516),
        (121.506, 30.1, None),
        (-149.35, 4.5, 1.6516),  # 10
        (-74.67, 5.0, None),
        (-42.391, 11.05, 1.57501),
        (-136.193, 9.1, 1.67),
        (-56.934, d14, None),
        (-97.001, 8.0, 1.51823),  # 15
        (-54.974, 3.1, None),
        (-54.65, 4.0, 1.55963),
        (-114.084, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4359269A/example-1")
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
