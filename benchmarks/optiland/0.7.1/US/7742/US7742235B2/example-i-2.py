"""Zoom lens, 6 elements, 4.7501 to 16.6225 mm, f/2.91852 to 6.20607. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62757, 12.9102, 2.7747, 3.9251, 0.893289),
    2: (2.19462, 5.3058, 8.9448, 3.1862, 0.867001),
    3: (2.67843, 1.356, 19.0009, 1.101, 0.909834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.62102, 0.000992546, -1.40756e-05, 4.25996e-07, 1.33195e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -5.88457e-06, 9.71502e-08, 2.50977e-08, -1.28748e-09, 2.2678e-11),
    6: (-0.216239, -0.000293181, 1.76984e-06, -6.38403e-07, 2.37553e-09, 0.0, 0.0),
    11: (0.0, 0.000515062, -1.07227e-05, 5.16505e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.000965716, -3.51255e-05, 1.27827e-06, -1.52609e-08, -1.44118e-12, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (53.39832, 1.0, 1.90366),  # 1
        (4.97707, 1.5133, None),
        (9.90846, 1.6, 2.14),
        (25.65453, d4, None),
        (INF, 0.35, None),  # 5
        (4.58435, 2.5, 1.883),
        (-126.19984, 0.4, 1.84032),
        (3.80605, 0.4769, None),
        (13.15784, 1.1441, 1.54422),
        (-11.70916, d10, None),  # 10
        (11.95744, 1.52, 1.68863),
        (-269.00643, d12, None),
        (INF, 0.78, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7742235B2/example-i-2")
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
lens = build(table, epd=epd, angle=38.194)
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
