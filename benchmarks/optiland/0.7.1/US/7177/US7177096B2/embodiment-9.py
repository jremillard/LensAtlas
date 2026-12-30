"""Zoom lens, 5 elements, 4.70 to 14.10 mm, f/3.5 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (9.09, 5.3, 1.027461),
    2: (4.81, 6.99, 1.02738),
    3: (0.41, 12.19, 1.042444),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00034448, -1.2838e-07, 4.2197e-06),
    4: (0.0, -0.0005, 0.0, 0.0),
    6: (0.0, -0.00036281, -1.9407e-05, 0.0),
    9: (0.0, 0.0060287, 0.0010162, 2.2e-05),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (31.583, 0.5, 1.85),  # 1
        (3.912, 1.34, None),
        (8.149, 0.89, 1.84666),
        (21.546, d4, None),
        (INF, 0.2, None),  # 5
        (3.882, 1.25, 1.82305),
        (250.0, 1.4, 1.74649),
        (2.363, 1.6, 1.58636),
        (18.868, d9, None),
        (INF, 0.9, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7177096B2/embodiment-9")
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
