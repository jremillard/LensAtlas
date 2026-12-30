"""Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.87 to 5.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d7, d17, d23
    1: (3.15399, 15.59673, 9.1398, 9.83843, 0.838027),
    2: (4.40188, 0.88574, 6.57143, 19.91397, 0.838028),
    3: (5.02674, 0.76427, 1.2, 28.8936, 0.837905),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.4926, 7.9141e-06, 1.132e-07),
    8: (0.0, -4.1738e-05, -8.3164e-08),
    18: (0.0, 2.4155e-06, 8.0301e-08),
}  # fmt: skip


def rows(d6, d7, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (38.8376, 1.5, 1.8061),  # 1
        (9.2768, 6.5, None),
        (175.0898, 1.0, 1.729157),
        (23.9322, 1.5, None),
        (20.0633, 3.3, 1.805181),  # 5
        (99.772, d6, None),
        (INF, d7, None),
        (22.732, 1.0, 1.592014),
        (32.5585, 2.0, 1.618),
        (-34.8847, 1.1, None),  # 10
        (INF, 1.0, None),
        (9.2861, 2.9, 1.772499),
        (665.9355, 1.0, 1.800999),
        (7.8954, 1.3, None),
        (64.4515, 1.0, 1.882997),  # 15
        (8.5043, 3.0, 1.49782),
        (-15.6727, d17, None),
        (48.3299, 2.7, 1.603001),
        (-97.7082, 2.82, None),
        (INF, 1.59, 1.51633),  # 20
        (INF, 1.0, None),
        (INF, 0.7, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8503092B2/example-4")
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
lens = build(table, epd=epd, angle=44.6549)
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
