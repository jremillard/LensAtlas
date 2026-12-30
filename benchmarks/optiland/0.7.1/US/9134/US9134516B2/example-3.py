"""Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d8, d20
    1: (1.91667, 17.63, 13.746496),
    2: (2.11111, 8.4, 17.836467),
    3: (2.17241, 2.5, 22.614489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.4129, 0.000144101, -6.12435e-08, 8.13617e-09, -6.44294e-11),
    4: (-8.0711, 0.000313414, -3.21846e-06, 4.49062e-08, -1.40653e-10),
    20: (-4.7168, 1.95185e-05, -1.47476e-06, 5.1611e-08, -7.20439e-10),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (28.0, 1.6, 1.6935),  # 1
        (8.495, 9.76, None),
        (200.0, 1.0, 1.77377),
        (15.838, 2.07, None),
        (100.0, 1.0, 1.49782),  # 5
        (14.186, 1.0, None),
        (14.374, 3.07, 1.834),
        (89.287, d8, None),
        (17.626, 1.2, 1.58144),
        (62.264, 4.2, None),  # 10
        (INF, 1.57, None),
        (13.076, 2.0, 1.49782),
        (-16.252, 0.8, 1.744),
        (38.478, 1.5, None),
        (14.779, 0.8, 1.72),  # 15
        (8.396, 2.24, 1.49782),
        (-70.521, 5.34, None),
        (51.335, 4.0, 1.49782),
        (-8.041, 1.0, 1.77377),
        (-21.845, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9134516B2/example-3")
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
lens = build(table, epd=epd, angle=50.25)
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
