"""Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21, d25
    1: (1.412, 16.526, 10.05937),
    2: (9.647, 8.291, 25.46096),
    3: (17.236, 0.701, 48.86055),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.3773e-05, -2.2589e-07, 9.5644e-09, -1.8713e-10),
    15: (0.0, -8.3931e-08, 8.1143e-08, 7.1265e-10, -4.544e-11),
}  # fmt: skip


def rows(d6, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-1072.3718, 2.7999, 1.834),  # 1
        (35.7628, 1.3715, None),
        (39.1536, 5.0772, 1.603),
        (-146.4984, 0.3388, None),
        (33.6347, 5.0, 1.55671),  # 5
        (-145.7942, d6, None),
        (-34.4494, 1.41, 1.7725),
        (48.5001, 0.75, None),
        (187.8219, 2.42, 1.80518),
        (-36.442, 2.0, None),  # 10
        (-589.6173, 1.94, 1.58313),
        (50.2001, 4.7, None),
        (INF, 3.61, None),
        (-26.7986, 2.87, 1.6393),
        (-14.1366, 0.3, None),  # 15
        (38.6798, 3.63, 1.61484),
        (-39.7672, 0.511, None),
        (-17.9337, 1.5, 1.7552),
        (80.2121, 2.6991, None),
        (129.1488, 4.4, 1.60311),  # 20
        (-19.8416, d21, None),
        (-28.8556, 3.61, 1.78472),
        (-19.925, 1.4222, None),
        (-20.7038, 1.8, 1.72916),
        (72.7471, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4854682A/embodiment-5")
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
