"""Projection television lens, 5 lenses, F/1.04, f = 86.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 813.83  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0971044, -4.62625e-07, -2.27461e-10, -9.28976e-14, 0.0),
    2: (-0.0654394, -1.53275e-07, -1.74467e-10, 1.71963e-14, 0.0),
    3: (0.00522738, -4.12887e-07, 1.59e-10, 2.96903e-14, 0.0),
    8: (-0.0189203, 1.17979e-07, 4.97916e-11, -1.84748e-14, 0.0),
    9: (-3.5801, -8.39792e-06, 4.61907e-09, -1.95134e-12, 2.78006e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (73.359, 15.32, 1.49407),  # 1
    (-562.04, 14.48, None),
    (-358.084, 3.47, 1.57096),
    (140.0, 11.57, None),
    (106.119, 26.18, 1.59143),  # 5
    (-109.591, 6.51, None),
    (408.278, 7.0, 1.49407),
    (-568.269, 42.36, None),
    (-30.941, 3.47, 1.49407),
    (-47.285, 6.02, 1.4455),  # 10
    (INF, 10.3, 1.54212),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4838670A/embodiment-7")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
