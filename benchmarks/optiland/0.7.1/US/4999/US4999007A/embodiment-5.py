"""Zoom lens, 5 elements, 8 to 16 mm, f/2 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3

POSITIONS = {  # entrance pupil diameter, d2, d3, d11, d13
    1: (1.99998, 44.13, 9.86, 2.0, 6.317843),
    2: (2.82499, 21.29, 8.492, 3.368, 6.317788),
    3: (4.0, 6.0, 6.543, 5.316, 6.318086),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.2892e-06, 2.8376e-08, -1.3982e-10),
    11: (0.0, 8.8431e-05, -1.618e-07, -4.218e-09),
}  # fmt: skip


def rows(d2, d3, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 2.0, 1.49216),  # 1
        (19.6849, d2, None),
        (INF, d3, None),
        (17.3408, 4.8606, 1.7859),
        (-355.5321, 0.2, None),  # 5
        (150.9988, 3.0965, 1.7725),
        (-32.3934, 0.8, None),
        (-11.1109, 1.0, 1.7847),
        (22.5539, 0.6, None),
        (37.4779, 2.6, 1.7725),  # 10
        (-10.5961, d11, None),
        (INF, 10.0, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US4999007A/embodiment-5")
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
lens = build(table, epd=epd, angle=27.5)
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
