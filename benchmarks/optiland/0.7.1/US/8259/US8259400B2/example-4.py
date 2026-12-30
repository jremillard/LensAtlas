"""Zoom lens, 14 elements, 16.5 to 53.3 mm, f/3.6 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d9, d14, d20, d25
    1: (4.58333, 29.65, 1.69, 11.08, 38.562458),
    2: (6.63265, 8.16, 7.4, 5.37, 57.903971),
    3: (9.0339, 0.69, 11.23, 1.54, 84.724546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4762e-05, 5.9408e-08, -7.241e-11, 6.812e-13),
}  # fmt: skip


def rows(d9, d14, d20, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (40.043, 1.9, 1.5168),  # 1
        (16.1, 0.17, 1.55389),
        (13.9, 11.0, None),
        (-114.885, 1.4, 1.804),
        (30.106, 3.0, None),  # 5
        (120.351, 1.28, 1.804),
        (50.332, 0.1, None),
        (33.144, 3.5, 1.80518),
        (838.075, d9, None),
        (31.539, 0.9, 1.7552),  # 10
        (16.806, 4.3, 1.5168),
        (-57.15, 2.06, None),
        (24.603, 2.1, 1.51823),
        (107.987, d14, None),
        (INF, 2.9, None),  # 15
        (-50.1, 2.75, 1.85026),
        (-14.65, 0.8, 1.7725),
        (104.52, 2.5, None),
        (INF, 1.2, 1.5168),
        (100.452, d20, None),  # 20
        (INF, 2.75, 1.48749),
        (-24.078, 0.1, None),
        (74.578, 4.72, 1.49782),
        (-16.452, 1.0, 1.801),
        (-49.26, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8259400B2/example-4")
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
lens = build(table, epd=epd, angle=42.3)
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
