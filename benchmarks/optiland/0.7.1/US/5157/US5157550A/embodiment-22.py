"""Zoom lens, 9 elements, 7 to 28 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d8, d11, d18
    1: (2.5, 27.991, 0.8, 0.8, 13.006505),
    2: (5.0, 8.728, 10.083, 10.78, 13.006282),
    3: (10.0, 0.5, 0.5, 28.591, 13.006584),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -3.2926e-05, 1.8308e-07, -3.4804e-09),
    15: (0.0, 0.00036432, 5.71e-06, 3.2459e-07),
}  # fmt: skip


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (26.765, 1.1, 1.6968),  # 1
        (11.508, 4.0, None),
        (-21.9263, 1.1, 1.6968),
        (17454.2482, 0.7, None),
        (329.6909, 1.7818, 1.80518),  # 5
        (-65.4528, d6, None),
        (55.6324, 2.4, 1.72916),
        (-65.1509, d8, None),
        (23.9611, 1.0, 1.80518),
        (13.3441, 5.2, 1.6968),  # 10
        (-104.0234, d11, None),
        (INF, 1.6, None),
        (-5.4348, 1.3133, 1.72916),
        (-6.3666, 3.5178, None),
        (12.9207, 0.8, 1.7847),  # 15
        (5.9133, 0.95, None),
        (9.8846, 2.3498, 1.7725),
        (-30.7105, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-22")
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
lens = build(table, epd=epd, angle=31.15)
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
