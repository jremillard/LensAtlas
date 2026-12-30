"""Zoom lens, 10 elements, 16.46 to 48.5 mm, f/3.56 to 6.36. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d5, d14, d16, d18
    1: (4.6236, 23.92, 5.34, 3.66, 10.046711),
    2: (6.54953, 6.4, 10.17, 11.54, 10.056322),
    3: (7.62579, 2.0, 13.02, 16.92, 10.007829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 3.80785e-05, 3.24996e-08, -7.75872e-11, -1.57872e-12),
    6: (0.0, -1.40463e-05, -4.76006e-08, 2.18077e-10, -1.70904e-11),
    13: (0.0, -8.28392e-05, -8.50079e-07, 1.22452e-08, -3.42932e-11),
    15: (0.0, -0.000128382, 4.23515e-06, -9.86336e-08, 1.12907e-09),
    16: (0.0, -8.33049e-05, 3.48272e-06, -6.94588e-08, 6.14665e-10),
}  # fmt: skip


def rows(d5, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (164.2409, 1.2, 1.83481),  # 1
        (13.2012, 0.12, 1.56093),
        (11.5762, 4.97, None),
        (19.9548, 2.43, 1.92286),
        (34.9021, d5, None),  # 5
        (14.5813, 0.9, 1.83441),
        (9.25, 3.36, 1.755),
        (52.3705, 1.6, None),
        (INF, 2.0, None),
        (11.1735, 0.7, 1.95375),  # 10
        (7.6414, 4.0, 1.497),
        (-45.2316, 1.4, None),
        (19.2894, 0.9, 1.795256),
        (11.989, d14, None),
        (-29.6878, 1.0, 1.80139),  # 15
        (56.3004, d16, None),
        (-345.3773, 4.2, 1.95375),
        (-32.7802, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11966032B2/example-8")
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
lens = build(table, epd=epd, angle=42.345)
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
