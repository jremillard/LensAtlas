"""Zoom lens, 25 elements, 5.2 to 41.6 mm, f/2 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 25
EPD = 0.26  # no value depends on it

POSITIONS = {  # d9, d16, d24, d25, d36, d46
    1: (16.9553, 0.819, 35.0553, 8.8341, 8.3005, 11.928652),
    2: (13.32, 25.5648, 13.9448, 5.5214, 10.4894, 13.052407),
    3: (8.5475, 41.782, 2.5, 2.0, 17.2889, 9.774229),
}


def rows(d9, d16, d24, d25, d36, d46):
    """Surfaces 1 to 46: radius, thickness, index."""
    return [
        (104.7575, 1.5, 1.69979),  # 1
        (43.8923, 22.0, None),
        (-102.0966, 1.5, 1.49845),
        (108.1695, 0.15, None),
        (69.2774, 5.0, 1.81265),  # 5
        (143.8087, 0.8, None),
        (156.5254, 1.5, 1.81265),
        (77.5399, 8.9, 1.62033),
        (-355.5114, d9, None),
        (211.4369, 1.2, 1.62058),  # 10
        (42.2932, 11.2, 1.49845),
        (-142.1304, 0.1, None),
        (70.1934, 5.8, 1.4572),
        (-256.016, 0.15, None),
        (48.4525, 4.5, 1.48915),  # 15
        (179.3501, d16, None),
        (61.6137, 1.0, 1.69974),
        (11.9154, 5.82, None),
        (-205.6944, 1.0, 1.61992),
        (25.4345, 0.15, None),  # 20
        (17.7766, 3.2, 1.81265),
        (46.8536, 2.13, None),
        (122.0583, 1.5, 1.69979),
        (67.2148, d24, None),
        (INF, d25, None),  # 25
        (186.104, 1.5, 1.82017),
        (-101.3449, 0.7, None),
        (-18.3936, 0.9, 1.5343),
        (24.2057, 0.5, None),
        (42.9796, 2.15, 1.82017),  # 30
        (-107.1809, 2.59, None),
        (25.4105, 1.3, 1.72311),
        (20.5253, 2.81, 1.49845),
        (68.645, 4.18, None),
        (56.6063, 2.3, 1.48915),  # 35
        (-42.9791, d36, None),
        (-234.5441, 1.8, 1.7762),
        (-134.0375, 0.2, None),
        (32.1197, 3.0, 1.49845),
        (-42.8673, 0.15, None),  # 40
        (17.8524, 4.0, 1.6052),
        (-50.6161, 0.996, 1.60718),
        (40.0275, 1.61, None),
        (-40.9076, 1.0, 1.85501),
        (40.0765, 1.8, 1.6052),  # 45
        (-1542.0944, d46, None),  # 46
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5631775A/embodiment-1")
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
