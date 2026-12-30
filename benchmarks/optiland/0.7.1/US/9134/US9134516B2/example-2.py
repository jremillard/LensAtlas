"""Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d7, d19
    1: (1.91667, 17.66, 13.751871),
    2: (2.11111, 8.41, 17.866967),
    3: (2.17241, 2.5, 22.672099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.4266, 0.000140036, -4.94433e-07, 6.7078e-09, -4.23849e-11),
    4: (-8.0504, 0.000333815, -2.30596e-06, 2.32236e-08, -4.68219e-11),
    17: (-189.4, -7.11673e-05, 7.32974e-07, -4.46117e-08, 7.00463e-10),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.0, 1.6, 1.693501),  # 1
        (8.6657, 8.5, None),
        (200.0, 1.0, 1.77377),
        (15.4086, 5.3617, None),
        (50.2686, 1.0, 1.49782),  # 5
        (12.9745, 3.1234, 1.834),
        (48.8592, d7, None),
        (10.7432, 1.2, 1.58144),
        (18.1159, 4.18, None),
        (INF, 1.0, None),  # 10
        (19.2017, 2.0, 1.49782),
        (-12.7503, 0.8, 1.744),
        (-115.2978, 1.5, None),
        (17.2461, 2.3597, 1.49782),
        (-9.1207, 0.8, 1.719995),  # 15
        (-32.7902, 5.2972, None),
        (80.8914, 1.0, 1.77377),
        (11.5205, 4.0, 1.49782),
        (-26.9694, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9134516B2/example-2")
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
lens = build(table, epd=epd, angle=50.15)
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
