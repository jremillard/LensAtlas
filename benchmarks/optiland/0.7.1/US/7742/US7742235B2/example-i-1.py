"""Zoom lens, 6 elements, 4.75 to 18.5227 mm, f/2.91857 to 6.48639. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62751, 14.3395, 2.7747, 4.5786, 0.902319),
    2: (2.21122, 6.3773, 9.0286, 3.5406, 0.870725),
    3: (2.85563, 1.356, 20.7698, 1.1596, 0.904224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.63292, 0.0010579, -5.83521e-06, -1.81866e-07, 2.11526e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -1.002e-06, -1.5413e-07, 6.70062e-09, -8.38648e-11, 1.34371e-12),
    6: (-0.200586, -0.000290849, -4.77571e-06, 1.92564e-07, -4.44167e-08, 0.0, 0.0),
    11: (0.0, -0.000295645, -1.10027e-05, -1.41491e-06, 0.0, 0.0, 0.0),
    12: (0.0, -6.95283e-05, -2.54335e-05, -5.33846e-07, -2.96027e-08, 9.51855e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (33.21619, 1.0, 1.9),  # 1
        (5.35925, 1.7791, None),
        (9.20486, 1.6, 2.14),
        (15.16452, d4, None),
        (INF, 0.35, None),  # 5
        (4.66268, 2.5, 1.80359),
        (-20.84682, 0.4, 1.80518),
        (4.11385, 0.4769, None),
        (16.49094, 1.1441, 1.7725),
        (-16.49094, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-20.15402, d12, None),
        (INF, 0.78, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7742235B2/example-i-1")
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
lens = build(table, epd=epd, angle=38.956)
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
