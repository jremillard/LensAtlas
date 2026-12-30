"""Zoom lens, 23 elements, 7.885 to 174.651 mm, f/1.88 to 2.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.39  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.205, 1.081, 61.399, 11.706, 40.61),
    2: (46.519, 4.831, 5.603, 14.729, 44.319),
    3: (62.263, 3.81, 10.927, 1.08, 37.921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.60962176, 1.5866563e-07, -8.1363474e-11, 5.5955206e-14, 1.2432558e-16, -2.4241647e-19, 1.9209953e-22, -8.0565621e-26, 1.7565861e-29, -1.571125e-33),
    11: (0.0, -8.918106e-08, -1.2862393e-10, 1.517979e-13, -2.1835099e-16, 2.8733824e-19, -3.0473094e-22, 2.0199727e-25, -7.2447428e-29, 1.0683067e-32),
    13: (0.0, 9.9054268e-06, 3.8349848e-08, -2.3922613e-09, 5.4810398e-11, -7.0625417e-13, 5.4273089e-15, -2.474997e-17, 6.1889389e-20, -6.5371001e-23),
    22: (-508.42153, 9.2957188e-06, -7.0473187e-08, 3.1041253e-09, -8.8458746e-11, 1.5514234e-12, -1.6672576e-14, 1.0623582e-16, -3.6663874e-19, 5.2559006e-22),
    23: (0.0, 4.5026773e-07, 2.2464195e-08, -7.5483647e-10, 1.0126281e-11, 7.4281351e-14, -3.9125133e-15, 4.7689418e-17, -2.5435869e-19, 5.0687574e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (-220.28834, 2.5, 1.8061),  # 1
        (148.43551, 0.643, None),
        (144.50705, 10.515, 1.43387),
        (3665.39059, 2.043, None),
        (2879.98814, 11.935, 1.43387),  # 5
        (-128.40314, 8.686, None),
        (88.70081, 18.071, 1.43387),
        (-461.21334, 3.002, None),
        (-208.94887, 5.75, 1.43387),
        (-129.90866, 2.479, None),  # 10
        (73.86033, 6.543, 1.788),
        (167.02084, d12, None),
        (289.15981, 0.8, 2.001),
        (18.76465, 6.032, None),
        (-51.87727, 0.8, 1.91082),  # 15
        (123.47024, 0.12, None),
        (99.95738, 8.436, 1.89286),
        (-15.43977, 1.0, 1.90043),
        (128.94908, d19, None),
        (36.90904, 4.678, 1.72582),  # 20
        (-341.17682, 1.0, 1.89286),
        (285.56435, d22, None),
        (-27.99616, 0.81, 1.83901),
        (44.60833, 2.682, 1.84661),
        (-128.84922, d25, None),  # 25
        (INF, 2.1, None),
        (1638.05225, 3.396, 2.001),
        (-48.54602, 0.976, None),
        (85.70766, 6.107, 1.51599),
        (-35.65632, 0.8, 2.001),  # 30
        (-153.85119, d31, None),
        (88.20453, 5.187, 1.51633),
        (-56.43156, 0.146, None),
        (33.92977, 4.969, 1.48749),
        (-258.98978, 0.8, 1.95375),  # 35
        (26.15479, 1.088, None),
        (26.73511, 8.368, 1.516),
        (-32.8229, 0.8, 1.95367),
        (-143.0237, 2.267, None),
        (153.174, 3.224, 1.82246),  # 40
        (-78.84468, 0.3, None),
        (INF, 1.0, 1.51633),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 10.418, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715093B2/example-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
