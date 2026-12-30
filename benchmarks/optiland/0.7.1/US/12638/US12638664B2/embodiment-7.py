"""Microscope built into a smartphone, 1x, embodiment 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.11  # no value depends on it
DISTANCE = 0.733  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-5.52, 0.0782, -0.0238, 0.0055, -0.000672, 1.31e-05, 6.9e-06, -5.82e-07),
    4: (-14.1, 0.146, -0.0438, 0.00363, 0.000438, -0.000103, 6.37e-06, -1.16e-07),
    5: (-3.74, 0.15, -0.102, 0.0139, -0.00237, 0.00286, -0.000757, 5.47e-05),
    6: (-6.57, 0.322, -0.302, 0.0173, 0.0657, 0.0157, -0.035, 0.00988),
    7: (-29.4, 0.363, -0.411, 0.296, -0.15, 0.0473, 0.00906, -0.0108),
    8: (12.8, 0.0743, 0.00688, -0.0588, 0.105, -0.0502, 0.00933, -0.0159),
    9: (-1.95, -0.0143, -0.0101, -0.06, 0.113, -0.0813, -0.0176, 0.0175),
    10: (0.0, 0.0174, 0.0177, -0.0222, 0.0367, 0.0322, -0.0715, 0.0185),
    11: (0.0, 0.0053, 0.0406, -0.0214, 0.0485, -0.0045, 0.00259, -0.00888),
    12: (-0.337, -0.00614, -0.00904, 0.0216, -0.0227, 0.0281, -0.00664, 0.0066),
    14: (-0.337, 0.00614, 0.00904, -0.0216, 0.0227, -0.0281, 0.00664, -0.0066),
    15: (0.0, -0.0053, -0.0406, 0.0214, -0.0485, 0.0045, -0.00259, 0.00888),
    16: (0.0, -0.0174, -0.0177, 0.0222, -0.0367, -0.0322, 0.0715, -0.0185),
    17: (-1.95, 0.0143, 0.0101, 0.06, -0.113, 0.0813, 0.0176, -0.0175),
    18: (12.8, -0.0743, -0.00688, 0.0588, -0.105, 0.0502, -0.00933, 0.0159),
    19: (-29.4, -0.363, 0.411, -0.296, 0.15, -0.0473, -0.00906, 0.0108),
    20: (-6.57, -0.322, 0.302, -0.0173, -0.0657, -0.0157, 0.035, -0.00988),
    21: (-3.74, -0.15, 0.102, -0.0139, 0.00237, -0.00286, 0.000757, -5.47e-05),
    22: (-14.1, -0.146, 0.0438, -0.00363, -0.000438, 0.000103, -6.37e-06, 1.16e-07),
    23: (-5.52, -0.0782, 0.0238, -0.0055, 0.000672, -1.31e-05, -6.9e-06, 5.82e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.517),  # 1
    (INF, 0.5, None),
    (-1.48, 0.842, 1.544),
    (-1.67, 0.052, None),
    (1.44, 0.494, 1.64),  # 5
    (0.91, 0.254, None),
    (1.95, 0.58, 1.544),
    (7.92, 0.409, None),
    (-2.72, 0.23, 1.64),
    (-7.68, 0.077, None),  # 10
    (-166.0, 0.643, 1.544),
    (-1.69, 0.493, None),
    (INF, 0.5, None),
    (1.69, 0.403, 1.544),
    (166.0, 0.077, None),  # 15
    (7.68, 0.23, 1.64),
    (2.72, 0.409, None),
    (-7.92, 0.58, 1.544),
    (-1.95, 0.254, None),
    (-0.91, 0.494, 1.64),  # 20
    (-1.44, 0.052, None),
    (1.67, 0.842, 1.544),
    (1.48, 0.5, None),
    (INF, 0.3, 1.517),
    (INF, 1.05, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12638664B2/embodiment-7")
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
print(json.dumps(out))
