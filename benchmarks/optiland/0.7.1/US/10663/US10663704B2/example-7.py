"""Zoom lens, 12 elements, 18.5 to 53.3 mm, f/3.63 to 5.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (5.09642, 0.8, 4.20131, 11.16869, 22.791714),
    2: (7.02576, 8.47829, 2.95126, 6.36877, 28.258052),
    3: (9.6036, 14.74203, 4.23229, 0.8, 39.053651),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-40.71, -9.89369e-09, -2.05283e-09, 1.18853e-11, -1.78987e-14),
    18: (3.8409, -0.000161115, 1.91543e-07, -6.86409e-08, 1.2338e-09),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (35.198, 0.8, 1.84666),  # 1
        (24.4358, 7.3655, 1.72916),
        (211.9356, d3, None),
        (82.8733, 0.8, 1.883),
        (10.8309, 6.4839, None),  # 5
        (-75.6483, 0.8, 1.788),
        (27.8532, 0.2, None),
        (19.3959, 3.8899, 1.84666),
        (-68.0805, d9, None),
        (-27.8595, 0.8, 1.806099),  # 10
        (-122.2398, d11, None),
        (12.8893, 3.0252, 1.741),
        (-32.29, 0.8, 1.846663),
        (422.4616, 0.8347, None),
        (INF, 2.6582, None),  # 15
        (24.2267, 1.3307, 1.795),
        (72.2003, 1.3014, None),
        (56.1806, 2.7586, 1.741),
        (-8.2233, 0.8, 1.883),
        (23.9411, 1.7172, None),  # 20
        (-25.3892, 1.3324, 1.64769),
        (-17.5029, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/example-7")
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
lens = build(table, epd=epd, angle=38.65)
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
