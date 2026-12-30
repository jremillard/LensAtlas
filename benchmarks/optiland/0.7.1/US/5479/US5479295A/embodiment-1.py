"""Zoom lens, 6 elements, 36.167 to 68.441 mm, f/4.1 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (11.2227, 10.04338),
    2: (5.9937, 24.10562),
    3: (2.4164, 42.31646),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-3.675, 2.483e-05, 4.534e-07, -4.302e-09, 4.078e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (15.409, 2.01, 1.74443),  # 1
        (28.4086, 1.26, None),
        (-17.501, 2.01, 1.744),
        (12.7641, 5.27, 1.48749),
        (-17.6935, 0.13, None),  # 5
        (32.7137, 2.64, 1.51835),
        (-19.9866, 2.0, None),
        (INF, d8, None),
        (-42.6036, 3.14, 1.81474),
        (-22.599, 3.89, None),  # 10
        (-11.0016, 1.51, 1.77279),
        (-70.6084, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5479295A/embodiment-1")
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
