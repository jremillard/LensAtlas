"""Zoom lens, 10 elements, 18.724 to 52 mm, f/3.6 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d15, d17, d19
    1: (4.68105, 1.0, 13.907, 8.71, 3.0, 18.037732),
    2: (8.87491, 14.288, 5.856, 8.71, 3.0, 25.540942),
    3: (13.0002, 20.264, 2.0, 8.71, 3.0, 32.067701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.5325e-05, -1.0361e-07, 7.1739e-10, -2.1249e-12),
    17: (0.0, 7.385e-05, 4.2773e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (53.2376, 1.6, 1.84666),  # 1
        (38.1514, 6.3571, 1.618),
        (-369.5355, d3, None),
        (37.0679, 1.2789, 1.755),
        (11.0, 5.1524, None),  # 5
        (-55.1564, 1.0, 1.804),
        (24.6508, 0.5019, None),
        (17.1923, 3.0456, 1.84666),
        (55.8429, d9, None),
        (-147.8871, 1.8235, 1.58313),  # 10
        (-38.8546, 0.966, None),
        (INF, 0.4673, None),
        (13.2618, 3.3759, 1.603),
        (-18.1264, 1.0943, 1.95),
        (-141.8073, d15, None),  # 15
        (32.4435, 1.9144, 1.7725),
        (-28.4962, d17, None),
        (-19.123, 1.1, 1.816),
        (55.1349, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10466454B2/table-7")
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
lens = build(table, epd=epd, angle=39.22)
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
