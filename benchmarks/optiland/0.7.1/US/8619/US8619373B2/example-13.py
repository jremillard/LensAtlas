"""Zoom lens, 14 elements, 10.46 to 109.66 mm, f/2.98 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d26, d32
    1: (3.51007, 1.2, 17.9482, 4.0, 16.6828, 0.492601),
    2: (4.53561, 3.9752, 11.7968, 3.2562, 23.4049, 0.49445),
    3: (7.86667, 16.4679, 5.6218, 2.3282, 38.8279, 0.491395),
    4: (18.7774, 33.9975, 1.1, 1.554, 50.6064, 0.495123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.1919, -2.0772e-05, -3.4885e-07, 4.1544e-09, -9.2312e-11),
    21: (6.2797, -0.00013863, -1.2499e-06, 1.7711e-08, -1.3519e-10),
    23: (-5.6773, 0.00013338, 1.1314e-06, -1.6398e-08, 9.6931e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (55.3286, 1.2, 1.92286),  # 1
        (41.2046, 3.97, 1.497),
        (-1382.8047, 0.5, None),
        (40.7219, 2.84, 1.603),
        (101.6759, d5, None),  # 5
        (371.2084, 1.0, 1.80139),
        (9.7057, 3.86, None),
        (-72.6688, 0.85, 1.816),
        (24.8973, 0.1, None),
        (18.5207, 3.55, 1.8081),  # 10
        (-27.1812, 0.45, None),
        (-20.6629, 0.85, 1.7725),
        (60.2134, d13, None),
        (INF, 0.1, None),
        (19.1988, 2.3, 1.603),  # 15
        (-36.1506, 0.23, None),
        (20.2585, 2.52, 1.51633),
        (-21.0481, 0.8, 1.85026),
        (-194.809, 1.91, None),
        (-12.9724, 1.0, 1.80139),  # 20
        (-63.0659, d21, None),
        (19.4562, 3.5, 1.61881),
        (-21.1844, 0.5, None),
        (64.9068, 0.8, 1.7725),
        (8.862, 2.95, 1.603),  # 25
        (80.4025, d26, None),
        (INF, 1.0, 1.5168),
        (INF, 1.5, None),
        (INF, 1.87, 1.5168),
        (INF, 0.4, None),  # 30
        (INF, 0.7, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8619373B2/example-13")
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
lens = build(table, epd=epd, angle=40.57)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
