"""Zoom lens, 19 elements, 4.36 to 172.12 mm, f/1.65 to 4.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.22  # no value depends on it

POSITIONS = {  # d8, d16, d17, d28, d31, d34
    1: (0.56, 41.6, 14.18, 2.5, 2.1, 5.383605),
    2: (33.2, 8.96, 6.64, 8.16, 3.98, 5.367115),
    3: (40.36, 1.8, 1.4, 3.81, 13.57, 5.361879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.838297, 4.15595e-05, 3.357e-07, 8.80528e-10, 1.96715e-11),
    21: (-3.69828, 0.000128809, -5.21399e-07, -1.63897e-09, 0.0),
}  # fmt: skip


def rows(d8, d16, d17, d28, d31, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (278.746, 1.55, 1.804),  # 1
        (40.451, 6.97, 1.497),
        (-235.578, 0.15, None),
        (66.244, 1.31, 1.6968),
        (41.33, 5.24, 1.497),  # 5
        (-765.109, 0.1, None),
        (34.458, 5.78, 1.497),
        (2176.812, d8, None),
        (650.036, 0.8, 1.804),
        (8.417, 3.24, None),  # 10
        (-80.003, 0.6, 1.7725),
        (20.386, 2.2, None),
        (-17.034, 0.6, 1.6968),
        (133.598, 0.09, None),
        (28.891, 2.64, 1.85478),  # 15
        (-26.717, d16, None),
        (INF, d17, None),
        (12.854, 4.9, 1.497),
        (30.948, 1.12, None),
        (11.3, 6.36, 1.497),  # 20
        (-27.899, 0.99, None),
        (-25.209, 0.7, 1.804),
        (13.309, 0.69, None),
        (23.46, 0.6, 1.7725),
        (7.612, 4.55, 1.497),  # 25
        (-34.298, 0.15, None),
        (11.551, 4.04, 1.497),
        (-29.708, d28, None),
        (-1055.074, 2.5, 1.95906),
        (-15.343, 0.4, 1.90525),  # 30
        (8.769, d31, None),
        (10.982, 0.5, 1.84666),
        (6.982, 4.32, 1.63854),
        (-20.298, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11762177B2/example-2")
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
