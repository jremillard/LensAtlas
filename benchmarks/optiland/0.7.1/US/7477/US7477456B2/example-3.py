"""Zoom lens, 8 elements, 6.5 to 18.54 mm, f/3.18 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.33  # no value depends on it

POSITIONS = {  # d6, d13, d15, d19
    1: (13.87, 6.72, 1.97, 0.38994),
    2: (6.6, 11.68, 2.07, 0.36928),
    3: (2.11, 20.17, 2.64, 0.31912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.8997, 0.00066468, 1.9894e-05, 7.4559e-07, 1.8635e-08, -3.3158e-09, 0.0),
    4: (0.0, -0.00025108, -4.3875e-05, -1.3435e-06, -4.3985e-09, 1.421e-09, 6.8846e-11),
    5: (0.0, -4.6698e-05, -1.9243e-05, -1.3691e-06, -4.7759e-08, -2.4043e-09, 0.0),
    6: (0.0, -0.00026621, -1.0389e-05, -6.0923e-07, -1.5691e-07, 3.1382e-09, 0.0),
    12: (0.0, -0.00037038, 8.1334e-05, 1.0256e-05, -2.065e-06, 0.0, 0.0),
    13: (0.0, 0.00083584, 6.8145e-05, 2.3787e-05, -2.6671e-06, 0.0, 0.0),
    14: (0.0, -0.00061976, 3.4854e-05, -2.8653e-06, 9.9452e-08, 0.0, 0.0),
    15: (0.0, -0.00049994, 4.8978e-05, -3.5923e-06, 1.1579e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-117.3254, 0.8, 1.525),  # 1
        (4.754831, 0.81, None),
        (6.039854, 0.98, 1.525),
        (5.23953, 1.09, None),
        (7.833425, 1.47, 1.607),  # 5
        (20.44105, d6, None),
        (9.693716, 1.2, 1.883),
        (210.6929, 0.2, None),
        (5.359257, 1.5, 1.73),
        (30.40548, 0.9, 1.847),  # 10
        (4.156421, 1.0, None),
        (-17.35794, 0.9, 1.525),
        (-14.34706, d13, None),
        (19.59119, 1.7, 1.525),
        (-12.83547, d15, None),  # 15
        (INF, 0.39, 1.548),
        (INF, 0.67, None),
        (INF, 0.5, 1.516),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7477456B2/example-3")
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
