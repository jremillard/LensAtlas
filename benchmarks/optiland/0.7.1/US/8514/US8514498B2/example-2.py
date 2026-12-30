"""Zoom lens, 10 elements, 3.6 to 42.6 mm, f/1.66 to 2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d16, d19
    1: (2.16867, 0.5, 15.74, 6.88, 3.15),
    2: (5.58216, 9.43, 6.81, 3.63, 6.4),
    3: (17.3171, 15.14, 1.1, 5.91, 4.12),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.6096, 0.000286941, 0.0, 9.68112e-05, 0.0, -4.80627e-06, 0.0, 7.83192e-08, 0.0),
    14: (-105.571, -9.66093e-05, 0.0, 2.71824e-05, 0.0, -3.52093e-06, 0.0, 7.47196e-08, 0.0),
    17: (1.9466, 0.0, -0.000358487, 0.0, 3.34266e-05, 0.0, -3.78002e-06, 0.0, 1.51504e-07),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (60.506, 0.95, 1.84666),  # 1
        (18.017, 4.8, 1.63854),
        (-131.671, 0.17, None),
        (17.081, 2.58, 1.83481),
        (55.002, d5, None),  # 5
        (217.822, 0.55, 1.883),
        (5.243, 2.08, None),
        (-16.069, 0.55, 1.7725),
        (9.946, 0.69, None),
        (10.564, 1.18, 2.10467),  # 10
        (34.028, d11, None),
        (INF, 0.9, None),
        (7.139, 3.02, 1.58313),
        (-45.493, 0.13, None),
        (7.847, 0.55, 1.84666),  # 15
        (5.568, d16, None),
        (12.138, 3.01, 1.55332),
        (-6.185, 0.5, 1.84666),
        (-10.906, d19, None),
        (INF, 1.86, 1.51633),  # 20
        (INF, 4.06, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8514498B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens = build(table, epd=epd, angle=34.78)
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
