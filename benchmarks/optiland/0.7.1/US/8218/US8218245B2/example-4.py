"""Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d13, d16, d22, d29
    1: (1.0, 2.03, 19.91, 10.31, 0.65),
    2: (13.52, 2.03, 11.3, 6.18, 12.2),
    3: (24.91, 2.03, 5.87, 2.84, 29.34),
    4: (45.69, 2.03, 3.32, 1.84, 36.37),
    5: (58.58, 2.03, 0.14, 1.2, 43.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-57.339, 3.31527e-05, -9.83234e-08, 2.94267e-10, -4.3304e-13),
    23: (-0.07, -1.59829e-05, -1.03495e-07, -9.05368e-10, 8.87364e-12),
    24: (-18595.299, -3.05742e-05, -4.23559e-07, 2.62174e-09, 5.67797e-13),
    29: (-101.899, 5.71762e-05, 7.60246e-07, -3.41864e-09, 9.322e-12),
}  # fmt: skip


def rows(d6, d13, d16, d22, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (88.806, 2.1, 1.85026),  # 1
        (55.537, 0.22, None),
        (55.183, 6.59, 1.497),
        (2593.257, 0.2, None),
        (58.191, 4.6, 1.497),  # 5
        (265.264, d6, None),
        (87.495, 0.08, 1.5194),
        (55.711, 1.4, 1.883),
        (13.219, 6.88, None),
        (-26.006, 1.0, 1.60311),  # 10
        (47.99, 0.2, None),
        (39.321, 3.94, 1.68893),
        (-25.47, d13, None),
        (-17.538, 1.0, 1.6968),
        (20.538, 3.3, 1.801),  # 15
        (-177.108, d16, None),
        (INF, 2.51, None),
        (29.528, 3.3, 1.497),
        (-53.401, 0.2, None),
        (26.783, 4.9, 1.58267),  # 20
        (-21.738, 1.0, 1.8061),
        (30.903, d22, None),
        (16.415, 4.1, 1.497),
        (946.366, 0.2, None),
        (63.794, 2.2, 1.51633),  # 25
        (-106.816, 0.37, None),
        (-215.224, 1.0, 1.79952),
        (17.756, 4.45, 1.51633),
        (-82.977, d29, None),
        (INF, 4.57, 1.51633),  # 30
        (INF, 31.02, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8218245B2/example-4")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
