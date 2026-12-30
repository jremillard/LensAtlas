"""Zoom lens, 16 elements, 10.35 to 39.33 mm, f/2.88 to 4.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d25, d29, d31
    1: (3.59375, 1.4, 16.5, 2.97, 3.49, 5.36),
    2: (6.81658, 17.99, 4.72, 7.76, 7.46, 8.45),
    3: (8.58734, 24.6, 3.13, 7.55, 15.25, 6.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.384955, 6.19189e-06, 1.39029e-07, -4.48947e-09),
    14: (406.61, 2.81417e-05, 4.04992e-08, -8.33981e-09),
    21: (-104.071, -2.47251e-05, 9.50983e-08, -8.10456e-09),
}  # fmt: skip


def rows(d5, d11, d25, d29, d31):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (57.507, 1.39, 1.95906),  # 1
        (48.745, 2.25, 1.497),
        (100.054, 0.17, None),
        (36.804, 4.41, 1.456),
        (60665.398, d5, None),  # 5
        (-273.625, 0.69, 1.95375),
        (11.228, 5.2, None),
        (-22.616, 0.69, 1.59282),
        (32.413, 0.18, None),
        (24.039, 1.93, 1.95906),  # 10
        (-1004.47, d11, None),
        (INF, 2.55, None),
        (14.613, 2.26, 1.883),
        (160.938, 3.06, None),
        (25.798, 0.75, 1.92286),  # 15
        (10.948, 1.67, None),
        (14.455, 2.21, 1.56907),
        (-21.884, 1.13, None),
        (-66.695, 0.6, 1.54814),
        (22.552, 0.45, None),  # 20
        (115.159, 1.41, 1.741),
        (76.806, 1.75, None),
        (26.058, 0.6, 1.72),
        (13.919, 2.46, 1.59282),
        (-98.855, d25, None),  # 25
        (-73.67, 0.74, 1.60323),
        (31.284, 0.77, None),
        (72.974, 1.05, 2.001),
        (372.494, d29, None),
        (16.692, 3.28, 1.497),  # 30
        (78.357, d31, None),
        (INF, 3.8, 1.51633),
        (INF, 1.0, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9880376B2/embodiment-7")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
lens = build(table, epd=epd, angle=39.2)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[30:-1])
print(json.dumps(out))
