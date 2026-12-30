"""Zoom lens, 8 elements, 4.33 to 17.19 mm, f/2.64 to 6.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d20
    1: (0.432989, 13.5732, 4.4992, 0.523917),
    2: (0.859985, 4.8966, 9.5387, 0.523638),
    3: (1.71901, 0.5, 19.6767, 0.522558),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8383, 0.0003718, 8.8555e-06, -1.1321e-07, 4.4606e-09),
    7: (-0.5382, 2.392e-05, 0.0, 0.0, 0.0),
    13: (1.0956, 0.00096783, 0.00011876, 0.0, 0.0),
    14: (133.0788, 0.0020102, 0.00022415, -3.0406e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (23.1083, 1.0, 1.8208),  # 1
        (4.7853, 4.1, None),
        (-49.9918, 0.7, 1.48749),
        (24.8321, 0.1, None),
        (12.2474, 1.65, 1.84666),  # 5
        (40.4933, d6, None),
        (5.7928, 1.5, 1.80139),
        (51.9966, 0.5, None),
        (INF, -0.4, None),
        (6.0016, 1.8, 1.71999),  # 10
        (89.1648, 0.4, 2.0033),
        (3.3191, 0.37, None),
        (4.702, 1.7, 1.49782),
        (26.1703, d14, None),
        (14.7916, 1.85, 1.49782),  # 15
        (-27.0686, 1.1894, None),
        (INF, 0.25, 1.5168),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7675688B2/example-2")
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
lens = build(table, epd=epd, angle=43.86)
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
