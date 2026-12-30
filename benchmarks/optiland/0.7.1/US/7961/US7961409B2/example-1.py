"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d16, d21
    1: (5.0, 31.694, 2.6, 15.164, 37.624283),
    2: (7.38298, 9.473, 7.957, 9.807, 54.432262),
    3: (8.7541, 2.002, 12.188, 5.576, 74.106503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.7914e-05, 5.5403e-08, -4.7221e-11, 1.0722e-12),
    14: (-1.0, -2.1349e-06, -1.7205e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (76.6711, 1.9, 1.5168),  # 1
        (16.196, 0.15, 1.55389),
        (13.6679, 9.2, None),
        (-108.01, 1.5, 1.5168),
        (25.3227, 1.2, None),  # 5
        (24.5263, 2.9, 1.71736),
        (66.3231, d7, None),
        (28.305, 1.0, 1.79504),
        (16.5196, 3.8, 1.5168),
        (-40.0046, 5.9, None),  # 10
        (23.3582, 2.4, 1.5186),
        (46.9081, d12, None),
        (INF, 0.4, None),
        (-37.8179, 2.4, 1.85026),
        (-12.0629, 1.0, 1.804),  # 15
        (99.4328, d16, None),
        (-345.92, 2.5, 1.5168),
        (-23.826, 0.1, None),
        (61.6524, 5.7, 1.48749),
        (-17.9642, 1.0, 1.85026),  # 20
        (-49.0586, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7961409B2/example-1")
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
lens = build(table, epd=epd, angle=38.7)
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
