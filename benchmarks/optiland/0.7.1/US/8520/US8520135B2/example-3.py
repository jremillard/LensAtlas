"""Zoom lens, 7 elements, 6.77084 to 25.40909 mm, f/3.6 to 5.4487. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d2, d7, d12, d14
    1: (1.88079, 0.46811, 10.58492, 3.53462, 3.65428),
    2: (2.70984, 3.55999, 6.65979, 8.16389, 3.11734),
    3: (4.66333, 6.8473, 0.80013, 11.69102, 5.65619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9358, 1.7221e-05, -8.4549e-07, 2.0978e-08, -3.8409e-11),
    2: (-1.4315, 1.7746e-06, 4.2666e-08, 1.7609e-08, -1.8044e-10),
    3: (8.5291, -0.00091235, 3.3157e-05, -5.2667e-07, 4.2126e-09),
    4: (-1.6973, 0.0006624, -4.969e-06, -1.8842e-06, 3.4072e-08),
    5: (122.947, 0.0012621, -6.1794e-05, 0.0, 0.0),
    6: (0.0, 0.0006, -3e-05, 0.0, 0.0),
    7: (0.0, 0.0, -2e-05, 0.0, 0.0),
    9: (-0.8591, 0.00010435, -1.1049e-07, -1.9982e-06, -2.4152e-07),
    10: (29.289, 0.00044251, -4.642e-05, -4.3674e-07, 0.0),
    13: (-4.9538, -2.0035e-05, 4.9528e-06, -2.3417e-07, 3.0514e-09),
}  # fmt: skip


def rows(d2, d7, d12, d14):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.4189, 2.2423, 1.497),  # 1
        (-49.9548, d2, None),
        (-40.0473, 0.7, 1.52542),
        (7.1803, 1.3239, None),
        (-129.9255, 0.5752, 1.63494),  # 5
        (-19.3026, 0.8, 1.58313),
        (16.3014, d7, None),
        (INF, -0.1, None),
        (4.4912, 1.9, 1.7432),
        (-40.0312, 0.1, None),  # 10
        (6.2476, 1.1, 1.92286),
        (2.9815, d12, None),
        (37.0133, 2.4341, 1.52542),
        (-9.2906, d14, None),
        (INF, 1.0, 1.51633),  # 15
        (INF, 1.2014, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8520135B2/example-3")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=32.8)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
