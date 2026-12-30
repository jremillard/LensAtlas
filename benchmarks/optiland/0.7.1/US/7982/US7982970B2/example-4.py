"""Zoom lens, 12 elements, 7.01 to 42.04 mm, f/3.1 to 4.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d12, d14, d24, d27
    1: (0.6, 10.34, 14.11, 12.69, 4.59),
    2: (6.72, 4.22, 4.62, 20.48, 6.28),
    3: (10.65, 0.3, 1.8, 25.17, 4.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.375709, -6.87536e-07, -2.74594e-07, -3.34517e-09, 5.46744e-11),
    17: (-0.319546, -3.44312e-05, -5.38007e-07, 3.09698e-09, 0.0),
    23: (-1.71905, -3.34666e-05, 2.77369e-06, -2.66243e-07, 9.10758e-09),
    25: (-0.0990052, 1.19499e-05, 3.10778e-07, -6.88274e-09, 7.59089e-11),
}  # fmt: skip


def rows(d6, d12, d14, d24, d27):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (INF, 0.0, None),  # 1
        (40.005, 1.2, 1.84666),
        (21.097, 4.57, 1.59201),
        (-1426.25, 0.05, None),
        (21.443, 3.07, 1.7725),  # 5
        (100.957, d6, None),
        (123.947, 0.7, 1.883),
        (8.597, 3.15, None),
        (-14.986, 0.55, 1.883),
        (28.647, 0.67, None),  # 10
        (24.004, 2.23, 2.14352),
        (-128.21, d12, None),
        (INF, 8.5, 1.834),
        (INF, d14, None),
        (INF, 0.75, None),  # 15
        (INF, -0.75, None),
        (7.916, 2.91, 1.6935),
        (-90.395, 0.57, None),
        (INF, 0.59, None),
        (-237.2, 0.7, 1.8061),  # 20
        (7.398, 1.52, None),
        (INF, 2.25, None),
        (14.747, 2.11, 1.497),
        (-24.75, d24, None),
        (18.8, 4.0, 1.6935),  # 25
        (-18.431, 0.6, 1.76182),
        (694.626, d27, None),
        (115.0, 0.81, 1.51633),
        (INF, 0.0, None),
        (INF, 0.4, None),  # 30
        (INF, 0.5, 1.49831),
        (INF, 1.11, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7982970B2/example-4")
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
