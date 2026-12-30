"""Zoom lens, 10 elements, 5.55 to 52.48 mm, f/3.58 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d11, d17, d19, d23
    1: (1.55028, 0.9, 10.4, 4.4, 3.5281, 0.483739),
    2: (5.30898, 15.2594, 1.6003, 5.4283, 9.2214, 0.425394),
    3: (8.95563, 20.3998, 0.7001, 15.3976, 3.269, 0.580569),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00033815, -3.9819e-06, 0.0, 0.0),
    7: (-0.1431, 0.00059085, 3.6574e-05, -3.2381e-07, 7.9874e-08),
    13: (-0.68, -0.00051347, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (49.2257, 0.9, 1.92286),  # 1
        (31.1379, 2.8, 1.49782),
        (-241.9161, 0.1, None),
        (21.805, 2.4, 1.729157),
        (57.955, d5, None),  # 5
        (66.9983, 0.9, 1.85135),
        (5.4606, 2.65, None),
        (-21.078, 0.6, 1.816),
        (13.1978, 0.4, None),
        (10.1022, 1.25, 1.94595),  # 10
        (54.7575, d11, None),
        (INF, 0.5, None),
        (6.1623, 2.2, 1.59252),
        (-12.3085, 0.55, None),
        (6.6513, 1.7, 1.729157),  # 15
        (-9.9468, 0.45, 1.85026),
        (3.8922, d17, None),
        (10.2562, 2.8, 1.48749),
        (-39.5485, d19, None),
        (INF, 0.21, 1.5168),  # 20
        (INF, 0.39, None),
        (INF, 0.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379319B2/example-2")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=37.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
