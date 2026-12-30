"""Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.88. Optiland 0.7.1.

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
    1: (1.64492, 13.7768, 2.7747, 4.2182, 0.891844),
    2: (2.25848, 5.7107, 8.5814, 3.7151, 0.869692),
    3: (2.8263, 1.356, 18.4868, 2.4331, 0.88796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.65953, 0.00230407, -7.27546e-05, 2.5741e-06, -7.70188e-08, 1.82432e-09, -1.19096e-11),
    3: (0.0, 0.0001087, -1.27248e-05, 3.93223e-07, -6.10505e-09, -7.18248e-11, 9.95377e-12),
    6: (-0.225155, -0.000298075, 5.33405e-06, -1.23773e-06, 2.34913e-08, 0.0, 0.0),
    12: (0.0, 0.000179016, -1.52889e-05, 6.51122e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.000532531, -4.17758e-05, 2.66353e-06, -9.39823e-08, 1.8634e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (42.42437, 1.0, 1.90366),  # 1
        (4.89776, 1.1847, None),
        (8.0891, 1.6, 2.14),
        (16.88754, d4, None),
        (INF, 0.35, None),  # 5
        (4.65929, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (19.29167, 0.4, 1.847),
        (14.65353, 1.1441, 1.66651),  # 10
        (-14.06101, d11, None),
        (18.75724, 1.52, 1.68863),
        (-27.55419, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-4")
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
lens = build(table, epd=epd, angle=38.2028)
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
