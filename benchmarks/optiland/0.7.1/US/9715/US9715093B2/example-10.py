"""Zoom lens, 23 elements, 7.886 to 152.2 mm, f/1.88 to 2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 26
EPD = 0.39  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.122, 1.088, 60.799, 10.322, 40.944),
    2: (45.815, 4.974, 4.675, 12.454, 46.356),
    3: (61.469, 3.185, 11.979, 1.092, 36.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.60962176, 1.5930638e-07, -3.9388856e-10, 7.3292759e-13, -7.9635455e-16, 5.8518578e-19, -2.9694185e-22, 1.0237514e-25, -2.163835e-29, 2.0843452e-33),
    11: (0.0, -5.6035431e-08, -3.3537701e-10, 5.6173978e-13, -6.9622958e-16, 5.8785097e-19, -3.7351231e-22, 1.7505973e-25, -5.3442204e-29, 7.5983247e-33),
    13: (0.0, 5.8904011e-06, 9.3953194e-08, -4.1994284e-09, 9.5299584e-11, -1.2723867e-12, 1.0329258e-14, -5.0182447e-17, 1.3406091e-19, -1.5127209e-22),
    22: (-508.42153, 1.6897153e-06, -2.6249696e-08, 7.0093711e-10, 5.6435709e-12, -5.3655894e-13, 1.0575808e-14, -1.0094913e-16, 4.8151827e-19, -9.1781023e-22),
    23: (0.0, 4.54201e-07, 4.456878e-08, -2.3684016e-09, 7.1266084e-11, -1.2325702e-12, 1.2530303e-14, -7.2065993e-17, 2.0779288e-19, -2.1309351e-22),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius, thickness, index."""
    return [
        (-222.63126, 2.5, 1.8061),  # 1
        (145.9342, 2.278, None),
        (177.12389, 13.992, 1.43387),
        (-213.90145, 0.12, None),
        (-683.50382, 7.0, 1.43387),  # 5
        (-185.04502, 8.358, None),
        (85.5295, 14.807, 1.43387),
        (-1103.67602, 1.683, None),
        (-381.76332, 5.89, 1.43387),
        (-137.94856, 2.318, None),  # 10
        (73.13339, 6.111, 1.788),
        (162.60559, d12, None),
        (179.22293, 0.8, 2.001),
        (18.97045, 5.342, None),
        (-72.64131, 0.8, 1.91082),  # 15
        (233.53242, 0.997, None),
        (-113.72219, 6.935, 1.89286),
        (-14.85434, 1.0, 1.90043),
        (368.97277, d19, None),
        (48.04797, 2.863, 1.74448),  # 20
        (-160.25034, 1.0, 1.89286),
        (-299.89763, d22, None),
        (-28.50548, 0.81, 1.8388),
        (35.28046, 2.992, 1.84661),
        (-185.13551, d25, None),  # 25
        (INF, 2.1, None),
        (436.10852, 2.931, 2.001),
        (-59.01731, 2.945, None),
        (134.52672, 5.273, 1.54724),
        (-33.05036, 0.8, 2.001),  # 30
        (-83.53831, d31, None),
        (93.55317, 5.289, 1.51633),
        (-50.43912, 0.12, None),
        (40.32268, 5.827, 1.48749),
        (-57.95691, 0.8, 1.95375),  # 35
        (31.69357, 0.961, None),
        (31.38593, 7.836, 1.5992),
        (-31.81357, 0.8, 1.95371),
        (-183.92038, 0.746, None),
        (146.23557, 4.203, 1.88225),  # 40
        (-78.97938, 0.3, None),
        (INF, 1.0, 1.51633),
        (INF, 33.0, 1.60859),
        (INF, 13.2, 1.51633),
        (INF, 10.403, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9715093B2/example-10")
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
