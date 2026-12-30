"""Zoom lens, 18 elements, 16.48 to 33.95 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d9, d12, d14, d22, d30
    1: (4.01951, 29.38, 4.49, 3.17, 12.5, 38.580767),
    2: (5.85366, 12.29, 6.04, 6.27, 5.44, 50.279793),
    3: (8.28049, 2.1, 4.72, 8.65, 1.25, 67.093506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.02e-05, 1.549e-08, -2.904e-12, -5.504e-15, 3.829e-18),
    2: (-0.987, -6.833e-06, -4.836e-08, 1.534e-10, 0.0, 0.0),
    7: (4.374, 1.866e-05, 1.958e-08, -4.067e-11, 0.0, 0.0),
    30: (12.944, 1.097e-05, 1.562e-08, -4.875e-11, 1.846e-13, -3.267e-17),
}  # fmt: skip


def rows(d9, d12, d14, d22, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (62.094, 3.0, 1.76684),  # 1
        (14.301, 11.26, None),
        (-133.42, 1.55, 1.883),
        (227.977, 2.78, None),
        (-61.001, 1.5, 1.883),  # 5
        (52.858, 0.44, 1.55389),
        (96.032, 1.5, None),
        (41.48, 6.14, 1.69895),
        (-69.496, d9, None),
        (35.662, 1.05, 1.84666),  # 10
        (19.096, 4.93, 1.60342),
        (-115.677, d12, None),
        (65.732, 2.83, 1.51823),
        (-65.732, d14, None),
        (INF, 3.22, None),  # 15
        (-144.424, 2.12, 1.70154),
        (-30.767, 1.0, 1.883),
        (36.062, 2.71, None),
        (-24.016, 0.8, 1.883),
        (-40.243, 0.4, None),  # 20
        (81.135, 2.62, 1.84666),
        (-57.748, d22, None),
        (31.111, 7.93, 1.49782),
        (-39.591, 1.1, 1.834),
        (78.618, 5.98, 1.49782),  # 25
        (-44.322, 0.15, None),
        (39.175, 1.1, 1.883),
        (20.218, 12.25, 1.48749),
        (-45.139, 1.6, 1.8061),
        (-76.729, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8199411B2/example-4")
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
lens = build(table, epd=epd, angle=54.0)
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
