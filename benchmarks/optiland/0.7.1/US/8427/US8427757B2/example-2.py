"""Zoom lens, 13 elements, 5.11 to 48.86 mm, f/3.87 to 6.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19
    1: (1.0, 15.06, 6.97, 4.13),
    2: (9.54, 6.52, 3.01, 8.09),
    3: (15.58, 0.48, 2.64, 8.46),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.29349e-09, 5.92276e-08, 3.58975e-10),
    6: (0.0, -5.02229e-06, -4.64566e-08, 5.60501e-10),
    7: (0.0, -1.79535e-05, -1.70267e-07, -1.34058e-10),
    9: (-0.062, 0.000877765, 2.30116e-05, -1.30857e-06),
    10: (0.0, -0.000160869, 3.94832e-05, -1.67268e-06),
    14: (1.855, -0.000407126, -1.01307e-05, 1.38015e-07),
    15: (11.561, 2.15113e-05, -7.05366e-06, 4.26788e-07),
    17: (-2.147, -0.0002026, 2.99789e-07, 2.60322e-07),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (98.044, 0.3, 2.00069),  # 1
        (14.655, 2.4, None),
        (INF, 12.0, 1.90366),
        (INF, 0.21, None),
        (440.266, 1.66, 1.7432),  # 5
        (-24.067, 0.2, None),
        (15.643, 2.82, 1.497),
        (-38.441, d8, None),
        (-8.106, 0.3, 1.902),
        (9.366, 0.5, None),  # 10
        (15.799, 2.11, 1.94595),
        (-7.459, 0.3, 1.883),
        (17.002, d13, None),
        (9.828, 1.59, 1.61881),
        (-84.989, 0.2, None),  # 15
        (INF, d16, None),
        (14.941, 3.19, 1.497),
        (-5.741, 0.3, 1.85026),
        (-9.027, d19, None),
        (37844.005, 0.3, 2.00069),  # 20
        (4.119, 2.71, 1.51633),
        (2300.054, 5.44, None),
        (195576.211, 0.3, 1.788),
        (15.551, 2.43, 2.00178),
        (-15.191, 0.2, None),  # 25
        (INF, 0.5, 1.5488),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, 0.37, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8427757B2/example-2")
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
