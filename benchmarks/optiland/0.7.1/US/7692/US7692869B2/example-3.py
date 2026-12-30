"""Zoom lens, 13 elements, 6.96 to 69.46 mm, f/3.15 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d15, d25, d29
    1: (0.5, 18.91, 1.317, 4.809),
    2: (8.317, 8.997, 11.825, 4.215),
    3: (20.5, 0.5, 22.537, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.000149146, -8.87989e-07, -5.13601e-08),
    17: (0.0, -3.15e-05, -4.58569e-08, 0.0),
    23: (0.0, 0.000446785, 1.40889e-06, 4.48084e-08),
    26: (0.0, 2.40604e-06, -5.06963e-06, 0.0),
    27: (0.0, 0.000104466, -9.30455e-06, 9.73798e-08),
}  # fmt: skip


def rows(d6, d15, d25, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (33.899, 0.8, 1.85186),  # 1
        (20.261, 0.2, None),
        (20.032, 3.366, 1.48814),
        (309.749, 0.2, None),
        (27.184, 2.413, 1.67536),  # 5
        (163.505, d6, None),
        (71.444, 0.8, 1.883),
        (6.787, 4.32, None),
        (-9.209, 0.7, 1.71589),
        (27.21, 0.327, None),  # 10
        (24.549, 1.771, 1.82631),
        (-18.473, 0.1, None),
        (INF, 4.25, 1.84666),
        (INF, 4.25, 1.84666),
        (INF, d15, None),  # 15
        (INF, 0.5, None),
        (8.158, 3.667, 1.54801),
        (47.265, 2.653, None),
        (8.903, 3.561, 1.4875),
        (-7.424, 1.548, 1.84666),  # 20
        (-3644.58, 1.387, None),
        (-18.273, 3.564, 1.86658),
        (18.035, 0.732, None),
        (11.675, 4.0, 1.79183),
        (-468.946, d25, None),  # 25
        (42.384, 2.698, 1.4875),
        (-11.471, 0.47, None),
        (-11.287, 2.682, 1.85839),
        (-20.905, d29, None),
        (INF, 1.357, 1.516),  # 30
        (INF, 1.0, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692869B2/example-3")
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
