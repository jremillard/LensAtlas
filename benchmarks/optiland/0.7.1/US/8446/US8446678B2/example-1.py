"""Zoom lens, 12 elements, 6.05144 to 29.96069 mm, f/3.5153 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d8, d13, d14, d19, d21
    1: (1.72146, 0.69759, 8.76403, 6.71328, 3.72701, 4.89961),
    2: (3.43898, 5.66725, 3.78602, 5.41478, 4.24678, 5.65635),
    3: (5.07808, 8.06683, 1.39487, 1.19762, 12.64233, 1.50013),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3249, 1.0839e-05, 7.8637e-08, -6.4086e-10),
    11: (-0.2922, 0.00031163, -9.517e-05, 4.6713e-06),
    12: (-1.0223, -0.00035011, 2.0097e-05, 0.0),
    13: (-4.8409, 0.00021889, -8.0961e-05, 4.5756e-06),
    15: (-0.593, 0.00015571, -1.0264e-05, 2.3514e-06),
    16: (-0.7654, 0.00066618, -1.8971e-05, 3.653e-06),
    20: (-0.5416, -5.547e-05, 6.2894e-06, -2.3499e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (61.4059, 1.0, 2.14352),  # 1
        (13.2975, 1.7, None),
        (INF, 9.8, 2.14352),
        (INF, 0.2, None),
        (36.4381, 2.2, 1.7432),  # 5
        (-25.7663, 0.15, None),
        (17.8315, 1.8, 1.8061),
        (-233.9279, d8, None),
        (-32.1125, 0.5, 1.816),
        (11.7079, 0.9, None),  # 10
        (-15.192, 0.6, 1.6935),
        (10.7991, 0.5, 1.73),
        (181.3108, d13, None),
        (INF, d14, None),
        (6.4405, 2.5, 1.83481),  # 15
        (-24.868, 0.15, None),
        (9.8973, 1.6, 1.6968),
        (-26.3168, 0.5, 2.00069),
        (4.5616, d19, None),
        (10.3753, 1.6, 1.5254),  # 20
        (46.5909, d21, None),
        (-168.9561, 0.6, 2.14352),
        (13.4785, 2.0, 1.51633),
        (-16.0741, 0.6, None),
        (INF, 0.8, 1.51633),  # 25
        (INF, 0.5005, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8446678B2/example-1")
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
lens = build(table, epd=epd, angle=36.7)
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
