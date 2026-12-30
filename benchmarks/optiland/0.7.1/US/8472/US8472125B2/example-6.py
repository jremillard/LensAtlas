"""Zoom lens, 7 elements, 6.331 to 17.312 mm, f/3.58 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d2, d9, d13
    1: (1.77091, 7.485, 1.495, 0.551),
    2: (2.01255, 4.584, 0.5, 4.42),
    3: (2.43831, 0.905, 0.299, 8.233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00150512, 0.000643329, -5.24537e-05, 7.02653e-05),
    4: (0.0, 0.0111651, 0.00202226, -0.000291277, 0.00032375),
    10: (0.0, -0.00471934, -0.000100792, 0.000216727, 1.06804e-06),
    11: (0.0, -0.00780656, -0.00075219, 0.000300546, -3.21351e-05),
    12: (0.0, -0.00501676, -2.94759e-05, 1.02364e-05, 1.10577e-07),
    13: (0.0, -0.00757986, 0.000162809, -2.36264e-05, 1.36748e-06),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-12.6582, 0.6017, 1.4874),  # 1
        (19.588, d2, None),
        (2.6477, 1.3355, 1.58913),
        (9.6106, 0.1004, None),
        (11.097, 0.5, 1.8291),  # 5
        (2.0182, 0.01, 1.514),
        (2.0182, 1.6639, 1.56909),
        (-5.6982, 0.1001, None),
        (INF, d9, None),
        (49.1135, 0.6, 1.53048),  # 10
        (2.8943, 1.5037, None),
        (5.1142, 1.1037, 1.53048),
        (6.1918, d13, None),
        (INF, 0.5, 1.5168),
        (INF, 0.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-6")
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
# From surface 13, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[12:-1])
lens = build(table, epd=epd, angle=29.503)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
