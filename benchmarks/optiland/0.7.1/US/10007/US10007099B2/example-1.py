"""Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d21, d23, d27
    1: (4.07429, 2.0, 23.992, 2.489, 2.594, 3.63, 1.123586),
    2: (7.516, 14.277, 8.813, 3.893, 7.308, 4.364, 1.252191),
    3: (17.6875, 26.978, 2.0, 13.003, 2.0, 5.723, 1.057977),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 7.4222e-06, -9.8313e-09, 1.9918e-09),
    16: (0.0, 8.6528e-05, -1.1015e-08, -1.3227e-10),
    20: (0.0, -0.00011988, -9.386e-07, 0.0),
    21: (0.0, -0.00012049, -6.4789e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (53.353, 1.2, 1.8467),  # 1
        (34.674, 6.416, 1.497),
        (402.87, 0.1, None),
        (38.442, 4.236, 1.6968),
        (191.178, d5, None),  # 5
        (312.305, 0.8, 1.9108),
        (11.384, 4.798, None),
        (-33.732, 0.8, 1.7725),
        (34.947, 0.1, None),
        (21.959, 3.793, 1.8467),  # 10
        (-24.154, 0.854, None),
        (-18.083, 0.8, 1.8348),
        (-130.439, d13, None),
        (INF, 0.1, None),
        (15.0, 2.454, 1.7308),  # 15
        (-64.765, 3.097, None),
        (-97.252, 0.8, 1.9037),
        (11.577, 4.36, 1.497),
        (-12.667, d19, None),
        (-968.683, 3.846, 1.5831),  # 20
        (-35.765, d21, None),
        (-66.082, 0.8, 1.8348),
        (22.247, d23, None),
        (35.757, 2.171, 1.6727),
        (-658.266, 13.5, None),  # 25
        (INF, 4.2, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10007099B2/example-1")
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
lens = build(table, epd=epd, angle=37.186)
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
