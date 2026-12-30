"""Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.5 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (1.0202, 15.30818, 8.76585, 4.01583, 2.371787),
    2: (12.17258, 4.1558, 2.98255, 9.79913, 2.371526),
    3: (15.26467, 1.06371, 10.66236, 2.11932, 2.371517),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 3.7671e-06, 0.0),
    7: (-1.7125, 0.0016207, -2.2989e-05),
    13: (-0.3382, -0.00033048, 0.0),
    22: (-100.0, -0.00027318, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (26.2824, 1.4, 1.92286),  # 1
        (21.0438, 5.9, 1.4565),
        (228.8413, 0.1, None),
        (17.1969, 5.3, 1.45457),
        (384.2679, d5, None),  # 5
        (-48.0949, 1.0, 1.85135),
        (4.3298, 2.2, None),
        (67.237, 1.0, 1.883),
        (14.7215, 0.6, None),
        (10.4892, 1.5, 1.94595),  # 10
        (35.3651, d11, None),
        (INF, 0.3, None),
        (5.3545, 2.1, 1.51428),
        (20.6091, 0.9, None),
        (22.0033, 1.0, 1.83481),  # 15
        (6.1272, 0.4, None),
        (10.2439, 1.8, 1.456),
        (-9.5325, 0.0, None),
        (INF, d19, None),
        (9.9547, 1.0, 2.00069),  # 20
        (6.7749, 2.6, 1.45559),
        (-50.2288, d22, None),
        (INF, 0.9, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040615B2/example-5")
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
