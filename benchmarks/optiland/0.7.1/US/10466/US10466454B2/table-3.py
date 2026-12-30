"""Zoom lens, 12 elements, 18.477 to 53.5 mm, f/3.63 to 5.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d3, d10, d22
    1: (5.09008, 1.0, 13.187, 17.322517),
    2: (7.29144, 14.075, 5.026, 26.487644),
    3: (9.50266, 25.532, 1.0, 34.937776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.92993e-06, -3.84277e-08, 5.03368e-10, -1.64069e-12),
    17: (0.0, 4.87068e-06, -6.89267e-08, 0.0, 0.0),
    21: (0.0, -3.24561e-05, -9.1028e-07, 2.25192e-08, -6.24358e-10),
}  # fmt: skip


def rows(d3, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (54.753, 1.5, 1.84666),  # 1
        (38.695, 5.554, 1.59319),
        (-34295.201, d3, None),
        (78.694, 0.16, 1.55389),
        (98.152, 1.2, 1.83481),  # 5
        (10.847, 3.606, None),
        (-970.417, 1.0, 1.83481),
        (23.052, 1.059, None),
        (17.651, 2.718, 1.80518),
        (124.24, d10, None),  # 10
        (756.198, 1.53, 1.744),
        (-42.339, 3.919, None),
        (INF, 2.0, None),
        (10.744, 4.744, 1.49782),
        (-14.187, 0.8, 1.85026),  # 15
        (-36.052, 2.298, None),
        (61.167, 0.8, 1.7432),
        (25.724, 3.68, None),
        (40.116, 2.998, 1.62004),
        (-27.927, 2.317, None),  # 20
        (-8.706, 1.0, 1.90366),
        (-17.386, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10466454B2/table-3")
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
lens = build(table, epd=epd, angle=39.444)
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
