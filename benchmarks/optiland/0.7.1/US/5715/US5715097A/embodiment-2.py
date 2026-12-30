"""Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d8, d17
    1: (24.08972, 3.35689, 45.70261),
    2: (10.8308, 3.35689, 55.09248),
    3: (0.76648, 3.35689, 68.73252),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
    8: (-0.8067, -7.475e-17, 9.1543e-09, -5.2379e-16, -2.2654e-12),
}  # fmt: skip


def rows(d6, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (71.0328, 2.6507, 1.6935),  # 1
        (15.2512, 5.85, None),
        (39.9917, 2.3412, 1.79668),
        (25.5024, 4.4493, None),
        (25.1339, 4.0233, 1.73037),  # 5
        (51.1596, d6, None),
        (222.6881, 2.1985, 1.49782),
        (-37.7354, d8, None),
        (INF, 0.1, None),
        (19.7647, 5.0, 1.54813),  # 10
        (-44.7509, 0.9, None),
        (-26.307, 7.2, 1.75692),
        (24.8929, 1.75, None),
        (-61.2128, 2.7159, 1.59318),
        (-21.3699, 0.7, None),  # 15
        (-42.1064, 2.0333, 1.49782),
        (-19.9963, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715097A/embodiment-2")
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
