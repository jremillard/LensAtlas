"""Compact zoom with a diffractive surface, 39.34 to 101.33 mm, example 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11
    1: (12.18031, 8.8),
    2: (6.34159, 29.46),
    3: (2.7, 62.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (252.707, 9.93041e-05, 6.93327e-07, -9.60319e-10, 1.26366e-10),
    7: (-26.9383, 7.45257e-05, -8.98532e-08, 1.6618e-08, 3.96775e-11),
    9: (-0.00314969, 1.10919e-08, -5.72024e-10, 4.69244e-12, 3.85573e-15),
}  # fmt: skip


def rows(d6, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (60.85682, 2.0, 1.49241),  # 1
        (119.05071, 2.55923, None),
        (-1570.55321, 1.5, 1.60342),
        (12.68943, 8.73457, 1.51633),
        (-12.5639, 1.0, None),  # 5
        (INF, d6, None),
        (-37.67224, 2.0, 1.49241),
        (-42.6015, 0.0, 1001.0),
        (-42.60342, 5.90749, None),
        (-8.64077, 1.5, 1.62299),  # 10
        (-20.625, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6154323A/example-9")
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
