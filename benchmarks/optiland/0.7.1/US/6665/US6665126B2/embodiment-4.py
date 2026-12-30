"""Lithography lens with mirrors, 193 nm, NA 0.7, table 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 49
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (0.0, 1.16419e-10, 1.12957e-15, -9.37828e-21, -4.66752e-25, 5.06427e-29, -1.85566e-33),
    51: (0.0, 1.06229e-09, -2.33769e-13, -1.28409e-18, -7.20355e-22, 5.77731e-26, -1.4782e-30),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (434.57513, 22.0, 1.560289),  # 1
    (36267.41, 82.0, None),
    (INF, 477.044163, None),
    (INF, 0.0, None),
    (-254.30195, 16.0, 1.560289),  # 5
    (-532.25303, 29.144125, None),
    (-204.79768, 16.0, 1.560289),
    (-421.29373, 13.323325, None),
    (INF, 1e-05, "mirror"),
    (285.25831, 13.323325, "mirror"),  # 10
    (421.29373, 16.0, 1.560289),
    (204.79768, 29.144125, None),
    (532.25303, 16.0, 1.560289),
    (254.30195, 537.666508, None),
    (INF, 0.0, None),  # 15
    (INF, 63.77886, None),
    (801.47063, 30.67531, 1.560289),
    (-741.91592, 0.1, None),
    (852.20028, 21.124661, 1.560289),
    (-1040.4167, 31.707289, None),  # 20
    (-270.54645, 26.18759, 1.560289),
    (600.4825, 18.319696, None),
    (774.95053, 41.436216, 1.560289),
    (-355.71105, 1.0, None),
    (1591.83158, 29.49029, 1.560289),  # 25
    (-556.23481, 53.458289, None),
    (854.87463, 16.0, 1.560289),
    (282.30181, 54.422763, None),
    (-261.43332, 24.488537, 1.560289),
    (-411.65692, 1.0, None),  # 30
    (1107.48205, 37.032421, 1.560289),
    (-513.59706, 246.56286, None),
    (423.57328, 28.982815, 1.560289),
    (76613.31446, 1.0, None),
    (237.50869, 16.0, 1.560289),  # 35
    (171.60021, 63.162192, None),
    (-285.36403, 50.0, 1.560289),
    (-902.91449, 95.05031, None),
    (-733.54713, 21.388284, 1.560289),
    (-375.20521, 1.0, None),  # 40
    (436.34842, 50.0, 1.560289),
    (264.04939, 12.0, None),
    (395.02148, 37.208539, 1.560289),
    (-792.61152, 1.0, None),
    (215.61815, 20.499145, 1.560289),  # 45
    (165.98868, 14.685149, None),
    (248.36356, 31.0, 1.560289),
    (3136.09812, -8.174425, None),
    (INF, 9.174425, None),
    (149.01853, 41.33145, 1.560289),  # 50
    (363.61783, 14.435195, None),
    (881.72413, 29.308297, 1.560289),
    (121.03439, 14.172084, None),
    (207.6518, 41.413236, 1.560289),
    (-639.91052, 0.1, None),  # 55
    (123.89834, 65.0, 1.501436),
    (609.59778, 0.1, None),
    (186.60911, 35.73294, 1.501436),
    (-313.58998, 15.000087, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
