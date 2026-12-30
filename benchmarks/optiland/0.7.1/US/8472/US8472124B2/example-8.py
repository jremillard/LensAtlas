"""Zoom lens, 10 elements, 4.79979 to 33.5998 mm, f/2.9486 to 5.9801. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16
    1: (1.62782, 0.3, 9.35831, 2.60068, 3.29013),
    2: (3.00888, 5.79503, 4.07745, 7.51586, 2.99363),
    3: (5.6186, 10.80364, 0.7, 14.94905, 1.49748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.5484e-05, 6.7032e-07, 2.6208e-09, 0.0),
    2: (0.0, -4.4436e-05, 6.0508e-07, 4.9964e-09, 0.0),
    3: (0.0, -2.9796e-05, 2.2967e-06, -2.1107e-08, 1.1132e-10),
    6: (32.7737, -0.00072854, 4.4767e-05, -1.0994e-05, 3.5289e-07),
    7: (0.0, -0.00027837, -7.9018e-05, 0.0, 0.0),
    8: (0.0, -0.0016089, 2.9889e-07, -3.6133e-06, 0.0),
    10: (0.164, -0.0019479, 7.4446e-06, 8.9493e-06, -3.9133e-07),
    11: (-6.0027, -0.00079393, 4.1451e-05, 1.1822e-05, 0.0),
    17: (0.0, -0.0012037, 1.9236e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (12.3956, 0.1, 1.67233),  # 1
        (9.4199, 2.9979, 1.6935),
        (31.0851, d3, None),
        (31.1783, 0.7, 1.883),
        (4.1032, 2.3, None),  # 5
        (-20.7918, 0.7, 1.67233),
        (-5.8661, 0.8, 1.6935),
        (-22.0338, d8, None),
        (INF, -0.3, None),
        (5.2051, 1.8017, 1.58313),  # 10
        (-8.5222, 0.1, None),
        (7.3282, 1.6052, 1.6968),
        (-11.1472, 0.3, 1.69895),
        (3.3715, d14, None),
        (-12.6078, 1.5, 1.53071),  # 15
        (-7.6804, d16, None),
        (17.8893, 1.2, 1.53071),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.55, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472124B2/example-8")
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
lens = build(table, epd=epd, angle=42.6)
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
