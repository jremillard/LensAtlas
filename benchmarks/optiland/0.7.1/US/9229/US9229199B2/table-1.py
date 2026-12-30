"""Zoom lens, 9 elements, 18.5 to 53.4 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d5, d17
    1: (5.13889, 34.89578, 18.032802),
    2: (6.39269, 17.29401, 26.936728),
    3: (9.08163, 0.98991, 50.742925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.316, -5.08061e-05, -1.12876e-07, 4.89934e-12, -2.18843e-12, -2.4867e-15),
}  # fmt: skip


def rows(d5, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (330.559, 1.6, 1.883),  # 1
        (17.0, 0.1, 1.49521),
        (12.84, 8.7841, None),
        (35.0398, 3.5, 1.84666),
        (142.9846, d5, None),  # 5
        (17.2242, 3.5, 1.49782),
        (-218.6039, 0.1, None),
        (26.4177, 2.0, 1.48749),
        (65.6239, 2.0, None),
        (INF, 0.5, None),  # 10
        (15.9648, 5.0, 1.49782),
        (-20.6539, 3.0, 1.883),
        (13.6534, 3.0738, None),
        (27.9861, 10.0, 1.49782),
        (-24.9793, 2.5, None),  # 15
        (-10.4022, 2.0, 1.5168),
        (-14.0274, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9229199B2/table-1")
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
lens = build(table, epd=epd, angle=39.0)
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
