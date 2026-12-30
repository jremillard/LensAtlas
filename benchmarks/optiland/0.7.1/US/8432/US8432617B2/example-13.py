"""Zoom lens, 17 elements, 4.68 to 92.89 mm, f/2.65 to 3.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d6, d14, d23, d27
    1: (1.76604, 1.0, 25.76, 1.27, 5.81),
    2: (5.23913, 18.99, 10.02, 5.45, 13.34),
    3: (23.6361, 34.7, 2.3, 9.04, 13.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -9.19823e-05, -8.80923e-07, 4.39702e-08, -1.24247e-09, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -0.000217277, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -0.000109771, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 0.000815873, 4.82675e-06, -2.20386e-06, 4.1051e-08, 0.0),
    29: (0.0, 0.00126016, 1.60282e-05, -3.90922e-06, 7.56282e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (47.8, 2.83, 1.94595),  # 1
        (31.497, 1.26, 1.69952),
        (37.076, 6.21, 1.48563),
        (-523.317, 0.1, None),
        (33.221, 3.17, 1.63246),  # 5
        (82.844, d6, None),
        (121.292, 1.1, 1.883),
        (7.694, 4.79, None),
        (-46.254, 0.8, 1.883),
        (12.396, 0.01, 1.514),  # 10
        (12.396, 4.87, 1.78472),
        (-12.684, 1.15, None),
        (-11.499, 0.8, 1.7725),
        (-300.876, d14, None),
        (INF, 1.3, None),  # 15
        (10.743, 4.93, 1.58913),
        (-78.051, 0.1, None),
        (28.041, 2.77, 1.84666),
        (10.632, 1.42, None),
        (14.23, 3.12, 1.497),  # 20
        (-36.985, 0.64, None),
        (64.157, 1.36, 1.53071),
        (34.607, d23, None),
        (19.13, 2.68, 1.497),
        (-119.09, 0.01, 1.514),  # 25
        (-119.09, 0.82, 1.804),
        (76.031, d27, None),
        (147.374, 1.63, 1.53071),
        (-67.939, 1.09, None),
        (INF, 4.0, 1.5168),  # 30
        (INF, 0.97, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8432617B2/example-13")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
lens = build(table, epd=epd, angle=38.935)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
