"""Zoom lens, 11 elements, 18 to 56 mm, f/3.55 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d22
    1: (5.07042, 0.5, 12.985, 2.491, 4.415, 0.955, 1.001798),
    2: (7.9375, 6.627, 4.996, 2.909, 3.996, 10.217, 1.006282),
    3: (12.3077, 19.439, 1.913, 4.905, 2.0, 18.089, 1.008317),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.82861e-05, -2.80618e-07, 9.22021e-09),
    11: (0.0, 7.34941e-05, -1.1092e-07, 7.4318e-09),
    15: (0.0, -0.000193234, -1.13457e-06, -2.45347e-08),
    16: (0.0, -0.00014168, -8.01688e-07, -9.50276e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (42.371, 2.2, 1.84666),  # 1
        (27.997, 7.469, 1.7725),
        (208.393, d3, None),
        (98.898, 1.2, 1.834),
        (11.821, 10.174, None),  # 5
        (-82.294, 0.8, 1.56384),
        (13.917, 2.746, 1.84666),
        (54.287, d8, None),
        (INF, 1.0, None),
        (11.292, 3.99, 1.58313),  # 10
        (-37.006, 1.579, None),
        (-38.215, 1.011, 1.72342),
        (8.307, 7.436, 1.497),
        (-14.821, d14, None),
        (-49.843, 3.518, 1.7433),  # 15
        (-19.928, d16, None),
        (-22.425, 1.0, 1.7859),
        (85.58, d18, None),
        (-628.884, 1.532, 1.90366),
        (-123.408, 12.0, None),  # 20
        (INF, 3.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9164259B2/example-2")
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
lens = build(table, epd=epd, angle=38.27)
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
