"""Zoom lens, 14 elements, 4.7 to 96.41 mm, f/1.68 to 3.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d26
    1: (0.85, 23.65, 9.0, 6.01),
    2: (23.4, 1.1, 12.54, 2.46),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0560328, -0.0041149921, 0.00018364647, 3.3503119e-05, 4.4975056e-06, 1.2544831e-07, -1.0879249e-07, -8.387959e-10, 1.4268776e-08),
    14: (-0.039348, -0.0045513577, 2.3781035e-05, 3.8009681e-06, -3.6405227e-07, 9.7489572e-08, 1.7253586e-08, -4.3923973e-09, 1.1433957e-08),
    16: (-0.223498, 0.0003791685, -8.5206069e-05, 9.1300765e-08, 2.3018321e-06, 7.1102863e-08, -4.234869e-08, -7.1522756e-09, 1.2391463e-09),
    17: (0.022419, 0.00062635247, -9.9135204e-05, 1.5749726e-05, 2.1862782e-06, -9.3532266e-08, -6.9161162e-08, -6.0886899e-10, 1.0226063e-09),
}  # fmt: skip


def rows(d7, d14, d19, d26):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (46.7867, 1.4, 1.92286),  # 1
        (29.467, 5.81, 1.497),
        (129.8106, 0.1, None),
        (34.9285, 3.65, 1.713),
        (98.15, 0.1, None),  # 5
        (29.5623, 3.2, 1.713),
        (65.3686, d7, None),
        (63.0691, 0.7, 1.90366),
        (5.309, 3.5, None),
        (-23.3657, 0.69, 1.883),  # 10
        (17.0091, 2.7, 1.92286),
        (-19.9463, 0.3, None),
        (28.2842, 0.9, 1.56865),
        (12.3094, d14, None),
        (INF, 1.0, None),  # 15
        (10.6177, 3.5, 1.80348),
        (428.2183, 0.1, None),
        (10.6114, 0.64, 1.92286),
        (7.2554, d19, None),
        (17.787, 3.2, 1.497),  # 20
        (-13.8569, 0.4, None),
        (-12.1875, 0.73, 1.92286),
        (-33.7746, 2.26, 1.618),
        (-16.2957, 0.1, None),
        (66.6844, 2.0, 1.83481),  # 25
        (-153.327, d26, None),
        (INF, 1.61, 1.5168),
        (INF, 1.36, None),
        (INF, 0.32, 1.5168),
        (INF, 1.75, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9069155B2/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
