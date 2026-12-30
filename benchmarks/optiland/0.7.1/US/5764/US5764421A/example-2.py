"""Zoom lens, 8 elements, 28.8 to 48.5 mm, f/4.12 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (17.8654, 8.719, 12.02173),
    2: (11.7716, 4.6207, 22.23196),
    3: (3.7, 1.8759, 33.0686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 3.2894e-05, 4.2075e-07, 5.8006e-09),
    11: (0.0, 8.16e-05, 3.552e-08, 3.0962e-09),
    13: (0.0, 1.1498e-05, 2.783e-07, -1.6181e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (84.4521, 1.8, 1.4645),  # 1
        (18.5223, 5.855, None),
        (23.3072, 3.1, 1.84666),
        (29.8295, d4, None),
        (13.9876, 2.319, 1.58313),  # 5
        (138.5307, 0.984, None),
        (INF, 1.5, None),
        (-16.9663, 0.989, 1.7555),
        (82.1808, 2.2, None),
        (31.7916, 3.595, 1.6779),  # 10
        (-20.6014, 0.5, None),
        (-30.2316, 1.493, 1.788),
        (-23.8231, d13, None),
        (-26.3239, 2.6, 1.7985),
        (-17.357, 3.58, None),  # 15
        (-16.2542, 1.48, 1.816),
        (-1883.4051, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5764421A/example-2")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
