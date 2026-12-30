"""Zoom lens, 9 elements, 6.8 to 32.66 mm, f/3.49 to 4.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d11, d15, d17
    1: (0.88, 11.55, 1.18, 1.95, 3.17),
    2: (5.17, 3.72, 0.96, 3.81, 5.83),
    3: (13.64, 1.44, 0.73, 8.34, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.826, 1.03379e-05, -2.01239e-07, 0.0, 0.0),
    3: (1.784, -2.77315e-07, -2.94961e-07, 2.43473e-09, -8.22779e-12),
    5: (-0.334, -0.000338011, -9.96792e-06, 4.76829e-08, -2.34761e-08),
    9: (0.0, -2.95167e-06, 6.99688e-06, -6.48133e-07, -6.22402e-08),
    11: (-324.76, 0.00160885, 3.65148e-05, 0.0, 0.0),
    16: (1.713, -9.38455e-05, 4.42581e-06, -1.51586e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d15, d17):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (16.179, 4.11, 1.497),  # 1
        (-34.04, 0.2, 1.63545),
        (-95.646, d3, None),
        (-33.31, 0.9, 1.8061),
        (4.647, 1.32, None),  # 5
        (7.649, 2.09, 1.92286),
        (16.056, d7, None),
        (INF, 0.1, None),
        (7.188, 2.7, 1.77377),
        (-5.392, 0.91, 1.68893),  # 10
        (54.673, d11, None),
        (17.95, 1.74, 1.6968),
        (-8.845, 0.72, None),
        (-10.921, 0.5, 1.90366),
        (7.234, d15, None),  # 15
        (14.599, 1.59, 1.81474),
        (-40.314, d17, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),  # 20
        (INF, 0.6, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7450314B2/example-10")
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
