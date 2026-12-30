"""Zoom lens, 17 elements, 18.54 to 33.95 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (22.618, 3.5, 4.734, 5.273, 18.156766),
    2: (9.438, 5.288, 2.946, 15.525, 18.236682),
    3: (0.5, 6.734, 1.5, 29.215, 18.358618),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.9719, -3.80899e-06, 3.65826e-09, -2.38771e-12, 7.43869e-16),
    2: (-0.9118, -1.21936e-06, 2.60285e-09, 9.42881e-13, 3.2223e-15),
    9: (0.0, -3.25645e-06, 5.35394e-10, 0.0, 0.0),
    21: (-0.5403, -1.02727e-06, -1.01707e-08, 9.24484e-11, -2.4057e-13),
    25: (0.0, 9.28617e-06, 1.98222e-09, 3.47233e-11, -1.62414e-13),
    29: (0.0, 8.29178e-06, -3.50865e-08, 1.26307e-10, -1.6007e-13),
    30: (0.0, 1.30379e-05, -4.40208e-08, 1.33306e-10, -1.56261e-13),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (64.13853, 2.0, 1.8208),  # 1
        (20.52237, 7.45, None),
        (42.79628, 2.0, 1.843),
        (23.01367, 14.005, None),
        (-42.12649, 2.0, 1.49782),  # 5
        (60.80104, 0.15, None),
        (55.48158, 6.486, 2.001),
        (-197.93506, d8, None),
        (46.12318, 12.702, 1.58313),
        (-26.66064, 1.5, 1.61772),  # 10
        (-71.59323, 0.15, None),
        (68.7253, 1.5, 1.51742),
        (35.19343, 8.395, None),
        (27.39712, 1.5, 1.84666),
        (20.26274, 11.974, 1.48749),  # 15
        (-34.96195, 1.5, 1.8),
        (-55.58525, d17, None),
        (INF, 4.0, None),
        (-144.55027, 1.5, 1.744),
        (20.23731, 4.012, 1.80244),  # 20
        (40.54944, 1.0, None),
        (INF, d22, None),
        (29.62933, 6.997, 1.49782),
        (-75.50908, 1.5, 1.88202),
        (-112.41227, 0.15, None),  # 25
        (34.10106, 1.5, 1.90043),
        (19.08383, 7.811, 1.49782),
        (56.0339, d28, None),
        (-135.0, 4.569, 1.7725),
        (-51.50452, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10379319B2/example-3")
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
