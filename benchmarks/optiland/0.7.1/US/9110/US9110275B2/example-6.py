"""Zoom lens, 13 elements, 4.42 to 137.3 mm, f/3.5 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d12, d19, d21, d24, d26
    1: (0.78, 31.98, 8.9, 2.45, 6.6, 7.55, 0.490864),
    2: (15.32, 13.65, 1.0, 9.19, 7.69, 9.74, 0.486604),
    3: (57.94, 0.91, 0.51, 12.33, 11.01, 6.16, 0.479325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0390568, -1.6879e-05, 3.95543e-06, 2.36638e-09, 2.62605e-10),
    14: (47.4952, 0.000177412, 6.42921e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (101.828, 1.3, 1.8061),  # 1
        (44.651, 4.67, 1.497),
        (-544.759, 0.18, None),
        (44.221, 3.53, 1.60311),
        (223.997, d5, None),  # 5
        (130.037, 0.7, 1.83481),
        (8.388, 4.82, None),
        (-31.438, 0.55, 1.7725),
        (26.043, 0.2, None),
        (16.571, 2.07, 1.92286),  # 10
        (81.582, d11, None),
        (INF, d12, None),
        (9.527, 3.13, 1.55332),
        (-100.156, 2.38, None),
        (25.317, 0.55, 1.64769),  # 15
        (9.112, 0.3, None),
        (12.844, 0.5, 1.84666),
        (9.629, 1.88, 1.51633),
        (-33.803, d19, None),
        (-46.756, 0.7, 1.48749),  # 20
        (14.142, d21, None),
        (16.794, 2.6, 1.83481),
        (-25.067, 0.45, 1.94595),
        (-82.741, d24, None),
        (INF, 0.6, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110275B2/example-6")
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
