"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d7, d12, d17, d22
    1: (5.13889, 31.694, 2.6, 10.588, 38.293556),
    2: (7.54348, 9.473, 7.957, 5.231, 55.149626),
    3: (9.05085, 2.002, 12.188, 1.0, 74.822749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4135e-05, 3.2982e-08, 7.9053e-11, 3.8408e-13),
}  # fmt: skip


def rows(d7, d12, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (120.075, 1.9, 1.5168),  # 1
        (16.0, 0.17, 1.55389),
        (13.619, 9.5, None),
        (-82.2133, 1.5, 1.5168),
        (31.2246, 0.5, None),  # 5
        (28.2589, 2.9, 1.72825),
        (94.9739, d7, None),
        (31.7022, 1.0, 1.80518),
        (18.6003, 4.0, 1.5168),
        (-40.8517, 4.6, None),  # 10
        (23.4934, 2.0, 1.618),
        (50.1283, d12, None),
        (INF, 2.0, None),
        (-38.605, 2.5, 1.85026),
        (-11.2143, 0.9, 1.804),  # 15
        (81.8324, 4.3, None),
        (INF, d17, None),
        (-169.228, 2.9, 1.5168),
        (-26.8105, 0.1, None),
        (74.6396, 5.6, 1.49782),  # 20
        (-16.9392, 1.0, 1.85026),
        (-36.9823, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7961409B2/example-3")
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
lens = build(table, epd=epd, angle=38.5)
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
