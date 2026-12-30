"""Zoom lens, 18 elements, 56.6 to 195 mm, f/4.46 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16

POSITIONS = {  # entrance pupil diameter, d5, d10, d23, d29
    1: (12.6906, 1.33, 14.51, 2.0, 1.0),
    2: (24.1563, 25.77, 4.23, 3.94, 13.12),
    3: (30.2326, 32.43, 0.8, 2.62, 24.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -4.6382e-05, 1.13035e-06, 6.99966e-09, -3.11259e-11, -6.86937e-13),
    18: (0.0, 4.72363e-05, 1.54569e-06, 9.36013e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (48.766, 3.0, 1.51633),  # 1
        (212.962, 0.2, None),
        (70.883, 1.5, 1.804),
        (31.184, 5.2, 1.497),
        (-375.597, d5, None),  # 5
        (-138.738, 0.9, 1.6968),
        (16.208, 2.7, 1.84666),
        (36.944, 2.05, None),
        (-36.879, 0.9, 1.834),
        (199.896, d10, None),  # 10
        (24.32, 3.6, 1.8061),
        (-227.27, 1.9, None),
        (14.148, 5.0, 1.497),
        (-347.93, 0.9, 1.92286),
        (25.659, 2.9, None),  # 15
        (INF, 3.1, None),
        (142.182, 2.2, 1.854),
        (5000.0, 3.5, None),
        (-102.959, 1.5, 1.92286),
        (-29.036, 0.6, 1.7495),  # 20
        (23.182, 3.0, None),
        (15.754, 2.8, 1.497),
        (-42.81, d23, None),
        (354.884, 0.6, 1.8061),
        (11.854, 2.0, 1.51823),  # 25
        (35.655, 10.51, None),
        (-31.777, 3.3, 2.001),
        (-14.648, 1.0, 1.60311),
        (-333.333, d29, None),
        (-199.416, 2.0, 1.84666),  # 30
        (-54.977, 15.0, None),
        (INF, 1.5, 1.544),
        (INF, 1.73, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9664885B2/table-3")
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
lens = build(table, epd=epd, angle=13.57)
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
lens = build(table, epd=epd, angle=4.01)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
