"""Zoom lens for television cameras, 22 elements, 8.5 to 127.5 mm, f/1.7 to 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d18, d21, d44
    1: (1.32, 51.65, 4.0, 6.49556),
    2: (41.58, 7.31, 8.08, 6.49578),
    3: (50.12, 5.67, 1.18, 6.494198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.0323637, 3.21318e-06, -3.97113e-09, -1.48889e-11, 3.06352e-14),
    18: (-0.0366073, -1.07011e-07, 9.22594e-09, -1.68952e-10, 4.38262e-13),
}  # fmt: skip


def rows(d10, d18, d21, d44):
    """Surfaces 1 to 44: radius, thickness, index."""
    return [
        (-251.088, 2.0, 1.81265),  # 1
        (157.249, 7.22, None),
        (234.983, 10.06, 1.43985),
        (-158.211, 7.14, None),
        (162.538, 8.51, 1.49845),  # 5
        (-316.01, 0.2, None),
        (108.347, 7.3, 1.62286),
        (2254.334, 0.2, None),
        (61.427, 6.65, 1.62286),
        (128.524, d10, None),  # 10
        (78.912, 0.8, 1.83945),
        (15.768, 7.79, None),
        (-41.835, 0.8, 1.77621),
        (60.569, 1.99, None),
        (33.469, 5.53, 1.85501),  # 15
        (-41.646, 1.17, None),
        (-28.573, 0.8, 1.77621),
        (133.163, d18, None),
        (-27.765, 0.8, 1.77621),
        (41.769, 2.81, 1.85501),  # 20
        (-859.593, d21, None),
        (INF, 1.0, None),
        (244.163, 8.93, 1.59446),
        (-21.523, 0.1, None),
        (-21.479, 1.15, 1.826),  # 25
        (-33.92, 1.0, None),
        (98.581, 4.68, 1.81264),
        (-83.599, 0.2, None),
        (64.365, 6.48, 1.50349),
        (-42.853, 1.15, 1.88815),  # 30
        (99.533, 35.0, None),
        (179.072, 5.22, 1.51825),
        (-40.529, 0.2, None),
        (-89.9, 1.15, 1.83945),
        (37.244, 5.85, 1.5343),  # 35
        (-87.624, 0.2, None),
        (51.541, 7.87, 1.48915),
        (-27.529, 1.15, 1.92859),
        (-146.517, 0.2, None),
        (51.769, 6.05, 1.48915),  # 40
        (-54.477, 4.5, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),
        (INF, d44, None),  # 44
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560016B2/example-3")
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
