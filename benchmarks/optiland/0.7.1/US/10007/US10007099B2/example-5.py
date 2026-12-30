"""Zoom lens, 14 elements, 14 to 100 mm, f/3.6 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d22, d25, d27
    1: (3.88889, 1.324, 21.043, 7.911, 2.802, 11.554, 1.074176),
    2: (7.4844, 12.639, 8.844, 6.367, 4.346, 22.038, 1.0487),
    3: (17.5439, 24.576, 1.97, 8.513, 2.2, 27.417, 0.979118),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.26008e-06, -1.12461e-07, -7.12245e-09),
    11: (0.0, -4.13799e-05, -1.90824e-07, -8.43392e-09),
    16: (0.0, -3.83814e-05, -1.45574e-08, 4.00546e-09),
    17: (0.0, 3.32806e-05, 3.50436e-07, 2.45802e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (48.898, 1.8, 1.84666),  # 1
        (32.654, 6.169, 1.497),
        (272.082, 0.3, None),
        (32.035, 4.572, 1.6968),
        (109.041, d5, None),  # 5
        (269.01, 1.2, 1.91082),
        (9.488, 5.286, None),
        (-219.618, 0.8, 1.7725),
        (25.498, 0.504, None),
        (23.223, 2.903, 1.84666),  # 10
        (-80.599, 1.0, None),
        (-46.624, 0.8, 1.83481),
        (33.992, 1.609, 1.84666),
        (INF, d14, None),
        (INF, 0.93, None),  # 15
        (10.618, 3.818, 1.73077),
        (-82.008, 1.817, None),
        (-89.945, 1.057, 1.90366),
        (7.459, 4.867, 1.497),
        (-24.493, d20, None),  # 20
        (30.345, 2.867, 1.58313),
        (-51.375, d22, None),
        (-72.731, 1.0, 1.83481),
        (20.048, 1.834, 1.6727),
        (73.09, d25, None),  # 25
        (INF, 4.2, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/example-5")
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
lens = build(table, epd=epd, angle=37.686)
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
