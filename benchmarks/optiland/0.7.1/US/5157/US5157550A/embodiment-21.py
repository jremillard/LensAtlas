"""Zoom lens, 9 elements, 6 to 24 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d8, d11, d15
    1: (2.14286, 30.18, 0.6, 1.0, 15.776742),
    2: (4.28571, 10.932, 11.209, 9.639, 15.776571),
    3: (8.57143, 2.4, 3.875, 25.505, 15.776751),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 5.5445e-06, 3.516e-08),
    5: (0.0, -6.3693e-05, -2.7231e-07),
    15: (0.0, 0.00042528, 2.6975e-05),
}  # fmt: skip


def rows(d5, d8, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (67.0952, 1.2, 1.72916),  # 1
        (13.4535, 2.6, None),
        (24.0199, 5.4, 1.80518),
        (-29.8765, 1.2, 1.7725),
        (15.5623, d5, None),  # 5
        (44.8181, 4.8, 1.72916),
        (-16.8876, 1.0, 1.80518),
        (-54.3473, d8, None),
        (28.3527, 5.2, 1.72916),
        (-19.7121, 1.0, 1.80518),  # 10
        (-47.641, d11, None),
        (INF, 2.2, None),
        (-4.6298, 1.0, 1.72342),
        (-7.1322, 2.0374, 1.72916),
        (-4.9321, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-21")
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
lens = build(table, epd=epd, angle=35.15)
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
