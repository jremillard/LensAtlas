"""Zoom lens, 13 elements, 10.82 to 48.96 mm, f/2.06 to 2.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d23, d25
    1: (5.25243, 0.98, 19.47, 12.48, 7.6, 13.0),
    2: (10.3538, 11.67, 8.78, 3.56, 7.27, 22.24),
    3: (18.687, 18.8, 1.65, 3.11, 4.75, 25.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.6923, 5.45306e-05, -1.48901e-07, 1.17373e-09, -6.90052e-13),
    16: (-33.2947, -9.75944e-06, 1.17407e-07, 2.14739e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d23, d25):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (58.427, 1.75, 1.85478),  # 1
        (31.43, 7.31, 1.497),
        (411.755, 0.17, None),
        (32.292, 5.38, 1.804),
        (149.281, d5, None),  # 5
        (413.905, 0.98, 1.83481),
        (11.808, 4.38, None),
        (1535.89, 0.73, 1.63854),
        (30.494, 3.01, None),
        (-22.344, 0.7, 1.48749),  # 10
        (288.871, 0.17, None),
        (34.927, 1.76, 1.95906),
        (518.903, d13, None),
        (INF, d14, None),
        (16.479, 5.62, 1.62229),  # 15
        (-50.071, 4.07, None),
        (83.026, 0.6, 1.72825),
        (14.396, 0.72, None),
        (18.635, 2.24, 1.49782),
        (21.104, 5.69, None),  # 20
        (28.087, 5.48, 1.48749),
        (-14.695, 0.76, 1.74),
        (-28.69, d23, None),
        (40.5, 3.29, 1.497),
        (-83.504, d25, None),  # 25
        (INF, 2.78, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9851582B2/example-2")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=36.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=16.8)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=9.34)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
