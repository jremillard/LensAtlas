"""Zoom lens, 16 elements, 10.51 to 107.09 mm, f/3.09 to 5.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d5, d14, d22, d29, d35
    1: (3.40129, 1.3, 18.4655, 4.5056, 14.8166, 0.500177),
    2: (6.17716, 12.8162, 8.0479, 2.8181, 29.2033, 0.500139),
    3: (12.8205, 30.2193, 3.3238, 1.7954, 42.1507, 0.500038),
    4: (18.1201, 35.9709, 1.3, 1.3, 46.7791, 0.500095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 1.3146e-05, -1.0696e-07, 1.6163e-10, 1.3273e-14),
    22: (-1.5287, -9.7684e-05, -7.5194e-07, 1.0715e-08, -8.3651e-11),
    24: (10.0, 0.00020568, 4.2479e-07, -1.2045e-08, 1.0677e-10),
}  # fmt: skip


def rows(d5, d14, d22, d29, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (62.9234, 1.2, 1.84666),  # 1
        (41.4487, 4.3, 1.497),
        (-1095.0606, 0.5, None),
        (50.3782, 2.65, 1.64),
        (210.9338, d5, None),  # 5
        (250.0, 0.15, 1.55389),
        (220.8785, 1.2, 1.816),
        (10.5756, 3.58, None),
        (-42.1978, 0.85, 1.816),
        (19.2084, 0.1, None),  # 10
        (16.8043, 3.45, 1.84666),
        (-32.5573, 0.3, None),
        (-32.6346, 0.85, 1.755),
        (47.6411, d14, None),
        (INF, 0.5, None),  # 15
        (16.3033, 2.45, 1.60311),
        (-31.1607, 0.1, None),
        (33.1851, 2.45, 1.497),
        (-15.5536, 0.8, 1.883),
        (325.4851, 1.55, None),  # 20
        (-14.2228, 1.0, 1.80139),
        (-30.6056, d22, None),
        (16.2509, 3.5, 1.61881),
        (-36.1517, 0.5, None),
        (21.4327, 3.0, 1.603),  # 25
        (-20.2471, 0.9, 1.7725),
        (13.6451, 1.3, None),
        (-169.7512, 2.0, 1.48749),
        (-20.6001, d29, None),
        (INF, 1.0, 1.5168),  # 30
        (INF, 1.5, None),
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),
        (INF, 0.7, 1.5168),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8619373B2/example-4")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
lens = build(table, epd=epd, angle=40.375)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
