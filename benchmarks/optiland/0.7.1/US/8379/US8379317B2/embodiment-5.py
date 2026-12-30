"""Zoom lens, 11 elements, 3.9875 to 18.122 mm, f/2.60838 to 5.4593. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d2, d8, d19, d21
    1: (1.52873, 0.2508, 23.2415, 4.3874, 3.589457),
    2: (2.3198, 1.7775, 8.3095, 8.895, 4.49887),
    3: (3.31947, 4.8058, 0.5008, 20.3693, 5.578348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.81915, -0.000152082, 2.33654e-06, 5.39756e-08, -9.02184e-10),
    6: (0.0, -0.000371267, -2.17506e-06, 1.96115e-07, -3.69473e-09),
    11: (0.0, -0.000224963, 1.95144e-06, -1.85152e-06, 1.15426e-07),
    16: (0.0, 0.00366678, -7.67127e-05, -2.55219e-06, 1.02005e-07),
    17: (0.0, 0.00336746, -9.35689e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (33.078, 3.361, 1.88467),  # 1
        (187.678, d2, None),
        (243.888, 0.4, 1.86731),
        (8.611, 3.116, None),
        (33.441, 0.5, 1.69384),  # 5
        (8.225, 2.693, None),
        (13.744, 1.386, 1.96213),
        (28.069, d8, None),
        (7.598, 1.56, 1.88723),
        (96.352, 0.15, None),  # 10
        (7.916, 2.04, 1.772),
        (-15.524, 0.008, 1.56732),
        (-15.524, 0.3, 1.92748),
        (4.666, 1.333, None),
        (INF, 1.975, None),  # 15
        (-5.46, 0.4, 1.53704),
        (-7.881, 0.1, None),
        (19.662, 1.366, 1.48716),
        (-9.922, d19, None),
        (11.183, 1.793, 1.50177),  # 20
        (133.123, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8379317B2/embodiment-5")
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
lens = build(table, epd=epd, angle=46.1998)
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
