"""Zoom lens, 10 elements, 3.6 to 43.73 mm, f/1.66 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d16, d19
    1: (2.16867, 0.5, 15.74, 6.75, 3.25),
    2: (5.6872, 9.43, 6.81, 3.59, 6.41),
    3: (17.492, 15.14, 1.1, 6.24, 3.76),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.6563, 0.000301286, 0.0, 9.37755e-05, 0.0, -4.68275e-06, 0.0, 7.33688e-08, 0.0),
    14: (-127.666, -7.84933e-05, 0.0, 1.84564e-05, 0.0, -3.20728e-06, 0.0, 6.74175e-08, 0.0),
    17: (2.3709, 0.0, -0.000425885, 0.0, 3.03188e-05, 0.0, -3.5264e-06, 0.0, 1.38179e-07),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (59.879, 0.95, 1.84666),  # 1
        (18.152, 4.77, 1.63854),
        (-131.017, 0.17, None),
        (17.236, 2.57, 1.83481),
        (56.402, d5, None),  # 5
        (200.73, 0.55, 1.883),
        (5.604, 2.03, None),
        (-16.48, 0.55, 1.804),
        (9.329, 0.82, None),
        (10.868, 1.16, 2.10467),  # 10
        (35.008, d11, None),
        (INF, 0.9, None),
        (7.122, 2.99, 1.58313),
        (-53.886, 0.13, None),
        (7.963, 0.55, 1.84666),  # 15
        (5.619, d16, None),
        (12.135, 3.31, 1.55332),
        (-6.365, 0.5, 1.84666),
        (-10.827, d19, None),
        (INF, 1.86, 1.51633),  # 20
        (INF, 4.06, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8514498B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=34.83)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
