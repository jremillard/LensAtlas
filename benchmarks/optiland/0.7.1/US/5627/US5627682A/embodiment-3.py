"""Zoom lens, 15 elements, 9 to 71.9 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.45  # no value depends on it

POSITIONS = {  # d7, d13, d16, d28
    1: (1.4, 16.3007, 22.4529, 13.92017),
    2: (18.3336, 3.1548, 18.6652, 13.92016),
    3: (26.4559, 12.6977, 1.0, 13.92003),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 8.3612e-06, 1.3128e-08),
    18: (0.0, -1.8313e-05, -4.5662e-08),
    26: (0.0, 0.0001701, 7.5527e-08),
}  # fmt: skip


def rows(d7, d13, d16, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (403.4986, 2.1, 1.84666),  # 1
        (83.8074, 5.82, 1.618),
        (-232.5669, 0.1, None),
        (63.3505, 4.1, 1.497),
        (-1692.5589, 0.1, None),  # 5
        (35.0932, 4.8, 1.497),
        (107.9306, d7, None),
        (-373.0576, 1.2, 1.72916),
        (12.7013, 4.7751, None),
        (-44.6535, 1.2, 1.741),  # 10
        (66.8377, 0.1, None),
        (23.8103, 2.3, 1.80518),
        (-240.8486, d13, None),
        (-45.4237, 1.2, 1.72916),
        (26.0782, 1.6, 1.7552),  # 15
        (56.5259, d16, None),
        (INF, 1.0, None),
        (16.1803, 2.8, 1.618),
        (-329.1617, 0.1, None),
        (14.0395, 4.177, 1.6516),  # 20
        (39.1906, 0.8, 1.68893),
        (13.6452, 0.5176, None),
        (15.3523, 3.9381, 1.6516),
        (308.9664, 0.3994, None),
        (-44.3779, 1.004, 1.7847),  # 25
        (12.1916, 2.5836, None),
        (40.6779, 1.8, 1.744),
        (-20.4704, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5627682A/embodiment-3")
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
