"""Zoom lens, 10 elements, 18.2 to 43.58 mm, f/3.15 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.91  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (13.81, 5.43, 3.38),
    2: (4.23, 6.19, 10.14),
    3: (1.07, 5.95, 17.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.95173e-06, 1.86983e-08, -2.57862e-11, 5.35818e-13),
    5: (0.0, -3.60233e-05, 6.33323e-08, -3.15737e-09, 2.19929e-11),
    11: (0.0, -8.49559e-05, -8.8834e-08, -1.25196e-08, 3.31415e-10),
    16: (0.0, -1.48553e-05, -7.01648e-07, 1.21614e-08, -1.83716e-10),
}  # fmt: skip


def rows(d4, d14, d18):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-96.288, 1.8, 1.7725),  # 1
        (14.859, 4.34, None),
        (21.917, 2.46, 2.0196),
        (35.824, d4, None),
        (19.378, 3.63, 1.59201),  # 5
        (-37.041, 0.1, None),
        (23.428, 1.93, 1.55332),
        (-75.05, 0.8, 1.84666),
        (100.131, 2.19, None),
        (INF, 2.0, None),  # 10
        (-29.976, 1.4, 1.73077),
        (14.572, 0.0, None),
        (14.572, 3.03, 1.55332),
        (-12.598, d14, None),
        (-26.629, 2.36, 1.80486),  # 15
        (-14.939, 3.46, None),
        (-9.182, 1.2, 1.804),
        (-106.903, d18, None),
        (-88.093, 3.2, 1.883),
        (-28.441, 0.1, None),  # 20
        (INF, 2.36, 1.5168),
        (INF, 1.1, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8547644B2/example-1")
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
