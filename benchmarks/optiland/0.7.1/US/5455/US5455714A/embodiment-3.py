"""Zoom lens, 6 elements, 28.5 to 78.5 mm, f/4.1 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (12.0, 13.546, 8.399163),
    2: (5.25, 7.343, 26.2998),
    3: (2.0, 2.2, 57.773232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00029744, 3.5745e-06, -2.1492e-08, 7.4218e-11, -1.1266e-13),
    2: (0.0, -0.00029995, 4.2036e-06, -2.6961e-08, 1.0283e-10, -8.6537e-14),
    7: (0.0, -3.5065e-05, -3.8185e-07, 1.4771e-08, -6.5331e-12, -1.7435e-12),
    8: (0.0, 1.5999e-05, -6.9678e-07, 2.2552e-08, -2.7314e-11, -2.9684e-12),
    10: (0.0, 0.00011498, -3.9348e-08, 5.5384e-08, -6.5697e-10, 1.8701e-12),
    11: (0.0, 0.00010556, 6.0116e-07, 8.1346e-09, 4.3543e-10, -4.3959e-12),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-252.01, 1.4, 1.7545),  # 1
        (31.662, 1.0, None),
        (23.99, 2.2, 1.84666),
        (31.545, d4, None),
        (16.428, 1.8, 1.8335),  # 5
        (11.919, 1.0, None),
        (13.564, 4.7, 1.5817),
        (-22.068, 1.0, None),
        (INF, d9, None),
        (-28.125, 2.8, 1.84666),  # 10
        (-20.904, 3.3, None),
        (-15.831, 1.1, 1.67),
        (397.919, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5455714A/embodiment-3")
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
