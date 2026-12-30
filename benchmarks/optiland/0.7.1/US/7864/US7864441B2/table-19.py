"""Zoom lens, 10 elements, 4.39 to 20.45 mm, f/3.51 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21
    1: (1.25071, 0.6, 9.57, 9.86, 1.8, 2.97),
    2: (2.03471, 5.83, 4.34, 6.04, 5.99, 2.6),
    3: (3.40833, 9.67, 0.5, 1.05, 10.93, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.49688e-05, -1.66327e-07, -1.53468e-09, 1.83307e-10),
    5: (0.0, -4.43998e-05, 6.79485e-07, -8.1212e-09, -1.64936e-10),
    6: (0.0, 6.4555e-05, 9.91432e-07, -1.73289e-08, -3.66996e-11),
    7: (0.0, 0.000132656, -1.01545e-06, 1.97526e-08, -6.8632e-10),
    12: (0.0, -0.000342007, -4.57563e-06, -3.60841e-07, 0.0),
    15: (0.0, -0.000391152, -6.95999e-07, 1.50407e-07, -5.07404e-09),
    16: (0.0, 0.000361646, -3.02044e-06, 3.29434e-07, -7.68518e-09),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.8, 2.00069),  # 1
        (11.397, 2.42, None),
        (INF, 9.5, 1.90366),
        (INF, 0.2, None),
        (18.943, 2.8, 1.6968),  # 5
        (-13.861, d6, None),
        (-21.431, 0.69, 1.83481),
        (18.21, 0.34, None),
        (43.1, 1.5, 1.92286),
        (-13.479, 0.7, 1.883),  # 10
        (18.361, d11, None),
        (6.504, 1.3, 1.59551),
        (9.104, 0.63, None),
        (INF, d14, None),
        (7.779, 3.72, 1.497),  # 15
        (-10.481, 0.15, None),
        (11.752, 3.13, 1.77377),
        (-12.412, 1.42, 2.0033),
        (5.701, d19, None),
        (11.5, 2.0, 1.497),  # 20
        (-115.635, d21, None),
        (INF, 0.5, 1.54771),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7864441B2/table-19")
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
lens = build(table, epd=epd, angle=48.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=23.04)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=11.15)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
