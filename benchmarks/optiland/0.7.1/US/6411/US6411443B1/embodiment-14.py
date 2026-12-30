"""Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d4, d7, d11, d14
    1: (5.6087, 0.94023, 2.21302, 11.25002, 4.65403),
    2: (7.57576, 8.03156, 6.82114, 5.25611, 20.34403),
    3: (10.2105, 13.8515, 10.36168, 1.37851, 48.97025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.0539, 0.00013858, -8.0346e-07, 1.6995e-08, -1.0963e-10),
    12: (-1.3032, 6.5513e-05, -6.616e-07, 4.4871e-10, -4.2205e-11),
}  # fmt: skip


def rows(d4, d7, d11, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-26.6127, 1.4986, 1.84666),  # 1
        (-81.1028, 0.0587, None),
        (139.8794, 3.3208, 1.48749),
        (-29.511, d4, None),
        (13.1607, 1.9087, 1.71736),  # 5
        (22.2256, 4.8712, None),
        (INF, d7, None),
        (-10.243, 2.2655, 1.80518),
        (-16.1242, 0.2483, None),
        (26.839, 3.7722, 1.51633),  # 10
        (-13.3135, d11, None),
        (-10.9326, 0.2775, 1.52288),
        (-12.6856, 1.25, 1.755),
        (-145400.0, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US6411443B1/embodiment-14")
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
lens = build(table, epd=epd, angle=33.07)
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
