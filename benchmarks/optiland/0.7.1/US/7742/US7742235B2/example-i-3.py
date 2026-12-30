"""Zoom lens, 6 elements, 4.75 to 16.6232 mm, f/2.91931 to 6.24411. Optiland 0.7.1.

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
    1: (1.6271, 12.7231, 2.7747, 3.8166, 0.892573),
    2: (2.14066, 5.7209, 9.2104, 2.4377, 0.861889),
    3: (2.66222, 1.356, 17.7817, 0.523, 0.920227),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.04746, 0.000434782, -4.45985e-06, 2.68778e-07, 7.65052e-09, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, 3.0772e-06, -3.30368e-07, 2.55601e-08, -8.95898e-10, 1.24061e-11),
    6: (-0.23668, -0.000353979, 4.71708e-06, -4.41748e-06, 5.97823e-07, 0.0, 0.0),
    11: (0.0, 0.000530285, -4.59845e-05, 6.18884e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.00104619, -5.49066e-05, -1.37954e-07, 3.11468e-08, -1.2956e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (348.71565, 1.0, 1.9),  # 1
        (5.11743, 1.0982, None),
        (8.60483, 1.6, 2.0017),
        (30.84142, d4, None),
        (INF, 0.35, None),  # 5
        (4.27847, 2.5, 1.80359),
        (-15.61139, 0.4, 1.80518),
        (3.70767, 0.4769, None),
        (16.23107, 1.1441, 1.7725),
        (-16.23107, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-14.0405, d12, None),
        (INF, 0.78, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7742235B2/example-i-3")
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
lens = build(table, epd=epd, angle=38.2096)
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
