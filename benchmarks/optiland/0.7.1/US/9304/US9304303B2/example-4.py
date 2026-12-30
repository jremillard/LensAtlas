"""Zoom lens, 16 elements, 4.11 to 140.19 mm, f/3.13 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d20, d23, d27
    1: (0.869, 38.312, 6.284, 4.711, 2.481022),
    2: (23.27, 11.399, 6.662, 22.059, 2.486012),
    3: (43.459, 1.884, 15.561, 26.272, 2.414744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.9995476e-05, 5.9300125e-08, -4.12397e-09, 5.6072596e-11),
    13: (0.0192, -4.5308335e-05, 1.6998131e-07, -1.0305262e-08, 1.3671803e-10),
    19: (0.0, 2.2433487e-06, -1.5924835e-05, 4.8187007e-07, -1.1986145e-08),
    20: (0.0, 0.00020224326, -1.1886985e-05, 3.943559e-07, -7.3914496e-09),
    24: (0.0, -0.0023059971, 0.00015375941, -8.9078357e-06, 1.8303116e-07),
    25: (0.0, -0.0034012937, 0.0002299218, -1.1446638e-05, 2.1662181e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (80.025, 1.577, 1.90366),  # 1
        (36.801, 4.894, 1.497),
        (-341.569, 0.1, None),
        (35.448, 4.005, 1.62229),
        (215.951, d5, None),  # 5
        (-582.835, 0.603, 1.91082),
        (8.727, 5.135, None),
        (-17.747, 0.749, 1.883),
        (14.842, 0.01, 1.514),
        (14.842, 2.672, 2.00272),  # 10
        (-55.848, d11, None),
        (INF, 1.15, None),
        (9.997, 3.059, 1.7433),
        (-24.0, 0.01, 1.514),
        (-24.0, 5.324, 1.834),  # 15
        (6.777, 0.01, 1.514),
        (6.777, 2.5, 1.618),
        (61.357, 0.943, None),
        (72.486, 1.2, 1.53048),
        (-101.244, d20, None),  # 20
        (13.565, 2.455, 1.57098),
        (-40.811, 0.615, 1.90366),
        (50.038, d23, None),
        (31.947, 1.761, 1.53048),
        (50.711, 0.618, None),  # 25
        (INF, 0.6, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-4")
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
