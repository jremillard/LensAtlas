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
    1: (1.91667, 17.61, 13.749339),
    2: (2.11111, 8.39, 17.726204),
    3: (2.17241, 2.5, 22.369266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.6939, 0.00018745, -7.97892e-07, 8.73931e-09, -4.94201e-11),
    4: (-7.8231, 0.000335058, -2.39539e-06, 2.38579e-08, -4.33031e-11),
    19: (-7.8154, 4.2451e-05, -4.63286e-07, 1.76308e-08, -1.79833e-10),
}  # fmt: skip


def rows(d7, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.0, 1.6, 1.693501),  # 1
        (8.7212, 8.5, None),
        (200.0, 1.0, 1.77377),
        (15.2455, 4.925, None),
        (55.1429, 1.0, 1.49782),  # 5
        (12.5779, 3.2623, 1.834),
        (52.4625, d7, None),
        (24.6817, 1.2, 1.58144),
        (440.2055, 4.21, None),
        (INF, 1.0, None),  # 10
        (11.2454, 2.0, 1.49782),
        (-21.2724, 0.8, 1.744),
        (24.8416, 1.5, None),
        (15.1047, 0.8, 1.719995),
        (8.4328, 2.3031, 1.49782),  # 15
        (-56.9377, 5.3, None),
        (34.2651, 4.0, 1.49782),
        (-8.6697, 1.0, 1.77377),
        (-28.5871, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9134516B2/example-1")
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
