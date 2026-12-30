"""Zoom lens, 12 elements, 4.7 to 14.5 mm, f/3.47 to 5.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d17, d19, d21
    1: (0.6, 13.29, 2.18, 3.1, 1.022851),
    2: (6.63, 3.96, 2.67, 8.54, 1.056365),
    3: (15.53, 1.09, 12.04, 3.24, 1.20209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 2.422e-05, -5.047e-08, 4.064e-10, -5.999e-12, 3.623e-14),
    16: (0.0, -0.007149, -0.0009739, 2.329e-05, -1e-05, 0.0),
    17: (0.0, -0.003853, -0.0008762, 5.384e-05, 0.0, 0.0),
    18: (0.0, -0.0006093, 3.127e-05, -1.646e-06, 0.0, 0.0),
    19: (0.0, -0.0006924, 1.865e-05, -8.754e-07, -8.9e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (15.317, 0.9, 1.75211),  # 1
        (12.345, 0.01, 1.514),
        (12.345, 3.78, 1.495997),
        (-95.512, d4, None),
        (-80.98, 0.7, 1.903658),  # 5
        (5.553, 2.59, None),
        (-26.327, 0.55, 1.487489),
        (6.442, 0.01, 1.514),
        (6.442, 1.61, 1.92286),
        (19.596, d10, None),  # 10
        (INF, 0.5, None),
        (4.206, 4.63, 1.60625),
        (-4.985, 0.01, 1.514),
        (-4.985, 0.5, 1.903658),
        (48.607, 0.5, None),  # 15
        (6.62, 1.02, 1.607),
        (6.369, d17, None),
        (17.653, 2.22, 1.53048),
        (-34.576, d19, None),
        (INF, 1.5, 1.5168),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599492B2/example-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
