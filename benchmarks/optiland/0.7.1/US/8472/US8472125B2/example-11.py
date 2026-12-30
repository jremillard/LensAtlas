"""Zoom lens, 5 elements, 4.749 to 12.942 mm, f/4.02 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d2, d4, d11
    1: (1.18164, 7.272, 2.098, 1.336),
    2: (1.6161, 2.117, 2.958, 5.624),
    3: (1.82282, 0.608, 1.024, 9.011),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00216013, 0.0011863, -0.000179126, 2.95581e-05),
    4: (0.0, -0.00308874, 0.00235627, -0.000353501, 6.77048e-05),
    6: (0.0, 0.000888847, 0.00052171, -0.000736543, 1.27051e-05),
    7: (0.0, 0.00723018, -0.00451061, -0.0057341, 0.000557955),
    8: (0.0, -0.023024, -0.0151543, -0.00917182, -0.00264712),
    9: (0.0, -0.0067839, -0.0136949, -0.00208024, 0.00175925),
    10: (0.0, 0.0011284, -0.000166988, 8.44998e-05, -5.28425e-06),
    11: (0.0, -0.00297572, 0.000292814, -6.99552e-05, 1.28303e-05),
}  # fmt: skip


def rows(d2, d4, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (24.1406, 0.8, 1.85),  # 1
        (4.8437, d2, None),
        (3.9385, 1.5655, 1.53048),
        (21.9017, d4, None),
        (INF, 0.0, None),  # 5
        (2.1411, 1.0187, 1.55989),
        (6.3667, 0.8591, None),
        (126.891, 0.6, 1.7985),
        (2.4313, 1.4168, None),
        (14.0519, 2.2338, 1.62913),  # 10
        (-5.7438, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-11")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=37.4)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
