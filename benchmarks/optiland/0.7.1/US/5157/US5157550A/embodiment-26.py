"""Zoom lens, 9 elements, 7 to 28 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d8, d11, d18
    1: (2.5, 27.898, 0.6, 1.6, 11.331205),
    2: (5.0, 7.991, 10.349, 11.758, 11.331355),
    3: (10.0, 0.6, 0.6, 28.898, 11.331201),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.516e-05, -4.2311e-07, 5.0898e-10),
    15: (0.0, 0.00030929, 1.8672e-05, -1.1931e-06),
}  # fmt: skip


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (44.9788, 1.0, 1.6968),  # 1
        (12.8493, 4.0, None),
        (-20.8212, 1.0, 1.6968),
        (-858.0492, 0.7, None),
        (-60.4314, 1.8, 1.80518),  # 5
        (-28.3267, d6, None),
        (92.1138, 2.6, 1.72916),
        (-52.8923, d8, None),
        (21.7443, 1.0, 1.80518),
        (12.7098, 5.6, 1.6968),  # 10
        (-101.6235, d11, None),
        (-5.8905, 1.3, 1.72916),
        (-6.5936, 0.8, None),
        (INF, 5.0758, None),
        (9.726, 1.0, 1.7847),  # 15
        (5.243, 0.9, None),
        (8.2226, 2.4, 1.7725),
        (161.8048, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-26")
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
