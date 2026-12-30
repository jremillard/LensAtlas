"""Zoom lens, 7 elements, 4.747 to 16.557 mm, f/2.86 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.65849, 14.5402, 2.7747, 4.4536, 0.898413),
    2: (2.35263, 5.5848, 7.6153, 4.3595, 0.855095),
    3: (2.92999, 1.356, 17.6378, 2.4331, 0.870941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.49182, 0.001008, -3.78e-05, 1.555e-06, -1.02e-08, -8.12e-10, 1.52e-11),
    3: (0.0, 0.0001087, -2.41e-05, 1.066e-06, -1.34e-08, -3.75e-10, 8.838e-12),
    6: (-0.212911, -0.000365, 2.488e-05, -8.4e-06, 9.511e-07, 0.0, 0.0),
    12: (0.0, 5.012e-05, 9.456e-06, -8.34e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.0004469, -3.48e-05, 4.387e-06, -3.34e-07, 8.036e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (34.4187, 1.0, 1.9),  # 1
        (5.19221, 1.4773, None),
        (8.06609, 1.6, 2.14),
        (13.45253, d4, None),
        (INF, 0.35, None),  # 5
        (4.39428, 2.1, 1.80359),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (17.44025, 0.4, 1.84666),
        (15.55812, 1.1441, 1.7725),  # 10
        (-15.55812, d11, None),
        (34.991, 1.52, 1.66547),
        (-19.99, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-8")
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
lens = build(table, epd=epd, angle=38.2374)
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
