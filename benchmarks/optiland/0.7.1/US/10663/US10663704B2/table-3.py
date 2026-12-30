"""Zoom lens, 13 elements, 18.401 to 52.001 mm, f/3.53 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d24
    1: (4.60024, 0.28473, 3.1228, 14.83468, 10.461973),
    2: (7.99954, 5.43545, 2.74904, 5.40185, 16.2365),
    3: (13.0002, 26.08863, 4.64651, 1.15494, 18.161435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (84.1749, 0.000674722, 2.72415e-05, -1.81387e-09, -2.78024e-07),
    19: (0.0, 0.000493035, 5.50621e-05, -3.63208e-06, -3.05333e-07),
}  # fmt: skip


def rows(d3, d9, d11, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (38.2502, 1.2, 1.84666),  # 1
        (26.7321, 9.0, 1.755),
        (70.874, d3, None),
        (30.2911, 1.0, 1.90366),
        (12.6889, 6.0, None),  # 5
        (35.9312, 1.0, 1.8042),
        (17.189, 1.0, None),
        (16.2094, 4.0, 1.92286),
        (59.1857, d9, None),
        (-45.6003, 1.0, 1.8061),  # 10
        (98.5667, d11, None),
        (53.9062, 1.0, 1.8042),
        (-107.1675, 0.7, None),
        (9.1711, 2.6, 1.755),
        (-24.2257, 0.6, 1.84666),  # 15
        (41.568, 1.0, None),
        (INF, 1.8944, None),
        (199.8522, 1.0, 1.5168),
        (-100.0, 1.0, None),
        (-27.5815, 3.9125, 1.51823),  # 20
        (-3.8056, 1.0, 1.816),
        (114.5395, 0.1, None),
        (36.4834, 2.3, 1.64769),
        (-48.3556, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/table-3")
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
lens = build(table, epd=epd, angle=38.36)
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
