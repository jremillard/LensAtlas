"""Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5001 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 35
EPD = 0.43  # no value depends on it

POSITIONS = {  # d14, d18, d49
    1: (1.9847, 6.3331, 9.2347),
    2: (2.0, 6.3178, 9.25308),
    3: (1.9817, 6.336, 9.22675),
}


def rows(d14, d18, d49):
    """Surfaces 1 to 49: radius, thickness, index."""
    return [
        (63.2836, 3.5, 1.8042),  # 1
        (32.8167, 9.1855, None),
        (51.6469, 2.5, 1.8042),
        (21.436, 9.5334, None),
        (158.8528, 2.0, 1.78637),  # 5
        (19.0012, 4.514, None),
        (23.4602, 14.0416, 1.56953),
        (-66.6478, 3.5943, None),
        (-59.8769, 15.0, 1.74062),
        (-12.786, 0.2, None),  # 10
        (-12.8328, 2.0, 1.81546),
        (174.3731, 2.1423, None),
        (2743.2667, 8.0357, 1.60555),
        (-24.9234, d14, None),
        (79.6291, 15.0, 1.48834),  # 15
        (-54.4042, 17.5119, None),
        (-39.8136, 3.0, 1.65446),
        (127.5514, d18, None),
        (-592.7472, 11.8268, 1.8467),
        (-54.3227, 0.2, None),  # 20
        (774.3452, 8.8933, 1.8467),
        (-107.4805, 0.2, None),
        (49.0836, 15.0, 1.8467),
        (74.4536, 36.0634, None),
        (-470.2245, 8.1388, 1.60373),  # 25
        (-47.7886, 1.8935, None),
        (-41.8081, 2.0, 1.76178),
        (50.5997, 72.3779, None),
        (-1002.2396, 8.46, 1.72883),
        (-79.6558, 98.9392, None),  # 30
        (164.8547, 4.7111, 1.84218),
        (-230.018, 1.2142, None),
        (-140.0696, 2.0, 1.59196),
        (2040.7234, 32.7875, None),
        (INF, 61.8829, None),  # 35
        (156.1488, 2.0, 1.8055),
        (64.0878, 4.2535, None),
        (146.262, 8.84, 1.55032),
        (-48.3282, 0.6276, None),
        (-51.4569, 2.0, 1.80458),  # 40
        (220.0491, 0.2, None),
        (105.3654, 10.9274, 1.55032),
        (-50.5269, 0.905, None),
        (-47.7352, 2.5, 1.80519),
        (-76.0549, 0.2, None),  # 45
        (94.9422, 6.6812, 1.72968),
        (-371.3053, 10.0, None),
        (INF, 95.0, 1.5168),
        (INF, d49, None),  # 49
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10816780B2/example-6")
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
