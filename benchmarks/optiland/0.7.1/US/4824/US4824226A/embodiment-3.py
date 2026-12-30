"""Zoom lens, 13 elements, 9.25 to 52.5 mm, f/1.65 to 2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (1.0, 19.769, 5.388, 8.454899),
    2: (12.951, 6.858, 6.348, 8.455267),
    3: (20.057, 4.6, 1.5, 8.455275),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (111.11111, 1.3, 1.80518),  # 1
        (34.11019, 4.8, 1.5168),
        (-60.62752, 0.1, None),
        (25.60764, 3.0, 1.713),
        (74.77106, d5, None),  # 5
        (111.11111, 0.9, 1.7725),
        (12.39389, 2.8, None),
        (-14.56022, 0.8, 1.713),
        (13.55883, 2.8, 1.80518),
        (-56.76601, d10, None),  # 10
        (-23.39904, 0.9, 1.805),
        (-340.72686, d12, None),
        (64.86738, 4.0, 1.7725),
        (-23.47176, 0.2, None),
        (INF, 2.0, None),  # 15
        (25.91534, 3.8, 1.713),
        (-78.84303, 2.1, None),
        (-17.04538, 0.8, 1.80741),
        (-149.8575, 7.3, None),
        (66.4617, 4.0, 1.6935),  # 20
        (-23.45352, 0.48, None),
        (39.58129, 0.8, 1.80518),
        (11.73938, 3.14, None),
        (17.08209, 3.8, 1.72),
        (-86.94366, 5.14, None),  # 25
        (INF, 5.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4824226A/embodiment-3")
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
