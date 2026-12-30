"""Zoom lens, 14 elements, 21.585 to 32.85 mm, f/4.5 to 5.65. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d23, d29
    1: (3.651, 5.603, 5.82, 5.10378),
    2: (11.131, 6.151, 2.538, 10.678291),
    3: (20.671, 6.609, 0.1, 16.25141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -4.1714e-06, 4.2167e-08, 9.213e-10, 1.7517e-11),
    28: (0.0, 2.5829e-05, 1.2129e-07, -3.3129e-10, 2.4481e-12),
}  # fmt: skip


def rows(d6, d13, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (-339.7273, 1.4, 1.85026),  # 1
        (34.8367, 6.7792, None),
        (83.7098, 4.025, 1.603),
        (327.4126, 0.1, None),
        (39.1459, 9.3653, 1.57444),  # 5
        (-79.0262, d6, None),
        (22.6291, 1.4, 1.757),
        (9.951, 1.0019, None),
        (17.5753, 2.5, 1.80518),
        (65.8266, 1.644, None),  # 10
        (-26.4053, 1.7, 1.6968),
        (-26.1199, 1.1, None),
        (INF, d13, None),
        (-46.674, 2.18, 1.603),
        (-20.1338, 0.85, None),  # 15
        (-27.5313, 2.25, 1.48749),
        (-13.5722, 0.2, None),
        (-161.1158, 3.05, 1.734),
        (-17.7338, 0.883, None),
        (-13.4699, 1.25, 1.69895),  # 20
        (32.3737, 0.354, None),
        (35.1267, 5.05, 1.603),
        (-19.685, d23, None),
        (-71.1125, 3.55, 1.84666),
        (-22.7892, 0.15, None),  # 25
        (-25.2759, 1.14, 1.84666),
        (-44.0253, 4.3383, None),
        (-15.2523, 1.1, 1.83481),
        (2407.1072, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5170292A/embodiment-4")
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
