"""Zoom lens, 8 elements, 39.135 to 111.52 mm, f/4 to 5.6. Optiland 0.7.1.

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

POSITIONS = {  # d4, d7, d12, d16
    1: (1.959, 8.264, 18.039, 7.0),
    2: (16.141, 2.539, 9.582, 24.606),
    3: (22.645, 2.553, 3.064, 56.376),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (64.536, -0.0002828, 1.4e-06, -3.32e-08, 1.484e-10),
    10: (-48.299, -5.833e-05, 2.487e-07, 2.687e-09, 2.328e-12),
    13: (-1.406, 1.283e-05, 7.901e-08, 7.864e-10, -3.91e-12),
    14: (0.104, 3.132e-05, 9.547e-08, 4.456e-10, 2.97e-12),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (25.097, 1.1, 1.65572),  # 1
        (18.697, 1.091, None),
        (18.659, 4.629, 1.6112),
        (46.28, d4, None),
        (251.809, 0.8, 1.83889),  # 5
        (9.997, 4.2, 1.81182),
        (61.0, d7, None),
        (INF, 1.639, None),
        (-63.799, 2.253, 1.80286),
        (36.064, 0.1, None),  # 10
        (40.515, 7.23, 1.67944),
        (-12.759, d12, None),
        (-17.769, 5.0, 1.84666),
        (-15.171, 1.095, None),
        (-15.907, 1.5, 1.6968),  # 15
        (-39920.342, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5687401A/table-3")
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
