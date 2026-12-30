"""Zoom lens, 13 elements, 4.41 to 137.37 mm, f/3.5 to 5.98. Optiland 0.7.1.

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
    1: (0.78, 31.67, 8.9, 2.48, 6.16, 7.58, 0.494952),
    2: (14.6, 13.43, 1.0, 9.3, 7.3, 9.61, 0.490907),
    3: (57.95, 0.92, 0.51, 11.75, 11.6, 6.16, 0.4559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0366103, -1.78814e-05, 3.37557e-06, 1.32227e-08, 2.62605e-10),
    14: (47.9111, 0.000176302, 5.9289e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d24, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (101.746, 1.3, 1.8061),  # 1
        (44.631, 4.67, 1.497),
        (-548.753, 0.18, None),
        (44.214, 3.53, 1.60311),
        (224.141, d5, None),  # 5
        (129.574, 0.7, 1.83481),
        (8.389, 4.81, None),
        (-31.707, 0.55, 1.7725),
        (25.971, 0.2, None),
        (16.564, 2.07, 1.92286),  # 10
        (81.904, d11, None),
        (INF, d12, None),
        (9.527, 3.15, 1.55332),
        (-97.262, 2.37, None),
        (25.154, 0.55, 1.64769),  # 15
        (9.108, 0.29, None),
        (12.859, 0.5, 1.84666),
        (9.599, 1.91, 1.51633),
        (-32.721, d19, None),
        (-43.951, 0.7, 1.48749),  # 20
        (13.977, d21, None),
        (16.862, 2.64, 1.83481),
        (-24.481, 0.45, 1.94595),
        (-77.267, d24, None),
        (INF, 0.6, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9110275B2/example-5")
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
