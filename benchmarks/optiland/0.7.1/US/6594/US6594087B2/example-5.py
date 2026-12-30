"""Camera lens, 16 elements, 7.26 to 74.752 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d16, d20, d23, d30
    1: (1.04546, 52.08237, 19.8377, 2.8551, 4.36441, 5.49442),
    2: (15.02846, 29.21796, 12.09302, 5.90624, 7.15116, 7.40121),
    3: (31.09889, 16.44547, 7.118, 9.13593, 6.72019, 9.57751),
    4: (46.16763, 7.46848, 4.38285, 11.32215, 5.0631, 11.78353),
    5: (59.30495, 2.5, 1.23876, 15.45881, 5.57919, 10.27488),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 7.1125e-06, 2.0512e-08, -5.1595e-11),
    17: (0.0, -1.5184e-05, -2.3566e-08, 3.436e-10),
    28: (0.0, 3.178e-05, -9.9597e-08, -5.2192e-10),
}  # fmt: skip


def rows(d6, d15, d16, d20, d23, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (78.121, 2.6, 1.84666),  # 1
        (52.5351, 0.0776, None),
        (53.2073, 6.8025, 1.60311),
        (159.3705, 0.2, None),
        (65.8776, 5.5331, 1.60311),  # 5
        (303.8063, d6, None),
        (163.0022, 1.5, 1.7725),
        (17.9806, 6.9388, None),
        (-95.4021, 1.3643, 1.7725),
        (31.9739, 3.3248, None),  # 10
        (-83.4161, 2.2162, 1.68893),
        (-51.8821, 1.2, 1.7725),
        (110.2656, 0.15, None),
        (52.7805, 4.8751, 1.68893),
        (-44.3555, d15, None),  # 15
        (INF, d16, None),
        (20.3453, 4.8644, 1.497),
        (-18.1397, 0.1995, None),
        (-17.0247, 0.9865, 1.58144),
        (-41.9737, d20, None),  # 20
        (-34.787, 1.6, 1.84666),
        (-15.234, 0.9, 1.51633),
        (20.701, d23, None),
        (21.6523, 1.2, 1.80518),
        (11.8448, 5.105, 1.497),  # 25
        (282.0413, 0.15, None),
        (18.6629, 5.4207, 1.497),
        (-35.6003, 0.15, None),
        (45.1746, 1.0526, 1.80518),
        (26.6635, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-5")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
