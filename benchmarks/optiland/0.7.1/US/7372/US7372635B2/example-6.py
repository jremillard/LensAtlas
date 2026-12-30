"""Zoom lens, 10 elements, 6.81 to 19.619 mm, f/3.39 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d11, d12, d17, d19, d21
    1: (0.74, 8.45, 5.11, 3.46, 2.48, 2.64),
    2: (4.2, 4.99, 2.7, 5.87, 2.88, 2.23),
    3: (8.46, 0.73, 1.5, 7.07, 3.43, 1.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -8.19158e-05, 3.34002e-06, -1.08892e-07, -5.75188e-11),
    6: (0.0, 1.31042e-06, 4.30663e-06, -1.72904e-07, 1.4734e-09),
    13: (0.0, 0.000253436, 1.89906e-05, 2.19136e-07, 1.07325e-07),
    14: (0.0, 0.000805926, 4.00283e-05, -1.91638e-06, 3.18754e-07),
    20: (0.0, -0.000184316, 3.22031e-05, -4.64601e-07, -1.47014e-08),
    21: (0.0, 0.000995128, 1.57768e-05, 1.249e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (-277.717, 0.8, 1.81333),  # 1
        (9.198, 1.4, None),
        (INF, 7.42, 1.847),
        (INF, 0.16, None),
        (14.077, 1.9, 1.7432),  # 5
        (-17.667, d6, None),
        (-601.518, 0.91, 1.883),
        (17.121, 0.77, None),
        (-19.04, 1.16, 1.883),
        (8.5, 1.25, 1.84666),  # 10
        (-65.492, d11, None),
        (INF, d12, None),
        (7.73, 2.29, 1.7432),
        (-28.247, 0.21, None),
        (9.103, 2.42, 1.69727),  # 15
        (-48.965, 0.83, 1.84666),
        (4.574, d17, None),
        (30.747, 0.8, 1.84666),
        (12.728, d19, None),
        (143.857, 3.51, 1.497),  # 20
        (-5.718, d21, None),
        (INF, 0.93, 1.54771),
        (INF, 0.94, None),
        (INF, 0.53, 1.51633),
        (INF, 0.1, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7372635B2/example-6")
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
