"""Zoom lens, 13 elements, 4.4072 to 38.5491 mm, f/2.67906 to 5.50315. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d4, d10, d21, d23
    1: (1.64505, 0.2508, 22.7508, 3.5948, 4.979291),
    2: (3.58876, 10.0642, 6.634, 5.8407, 8.414132),
    3: (7.00492, 18.9272, 0.5008, 19.2513, 5.547712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000281259, 6.1776e-06, -7.73502e-08, 3.26589e-10),
    6: (0.0, -0.000315341, -5.45723e-06, 2.18153e-07, -5.06461e-09),
    11: (0.0, -3.66737e-05, -6.96061e-06, 6.76429e-07, -2.83645e-08),
    18: (0.0, 0.00569582, -0.000165211, -3.59569e-06, 4.26675e-08),
    19: (0.0, 0.00513051, -0.000188291, 0.0, 0.0),
    22: (0.0, -0.000579573, 2.86286e-05, -7.17748e-07, 0.0),
    23: (0.0, -0.000545657, 3.58017e-05, -8.85125e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (26.216, 0.5, 1.99),  # 1
        (18.18, 0.01, 1.56732),
        (18.18, 3.218, 1.883),
        (92.503, d4, None),
        (33.926, 0.4, 1.883),  # 5
        (7.705, 3.116, None),
        (-200.0, 0.5, 1.88237),
        (9.802, 1.297, None),
        (13.127, 1.791, 1.99),
        (55.264, d10, None),  # 10
        (7.746, 1.537, 1.84075),
        (282.981, 0.15, None),
        (6.511, 1.803, 1.72141),
        (-13.245, 0.008, 1.56732),
        (-13.245, 0.3, 1.91333),  # 15
        (4.606, 1.442, None),
        (INF, 1.704, None),
        (-5.242, 0.4, 1.6077),
        (-8.587, 0.1, None),
        (17.822, 1.501, 1.487),  # 20
        (-9.156, d21, None),
        (8.254, 1.195, 1.48714),
        (16.352, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379317B2/embodiment-2")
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
lens = build(table, epd=epd, angle=43.3094)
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
