"""Zoom lens, 7 elements, 6 to 18 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d6, d8, d9, d13
    1: (2.14286, 33.926, 0.8, 1.0, 3.351, 13.66159),
    2: (3.92857, 12.562, 11.082, 8.38, 1.502, 15.510768),
    3: (6.42857, 8.51, 1.0, 17.391, 1.925, 15.087991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.0863e-05, 2.8936e-08, -3.9525e-11),
    13: (0.0, 0.00012919, -1.1835e-06, 2.0066e-07),
}  # fmt: skip


def rows(d3, d6, d8, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (46.8232, 5.0, 1.72825),  # 1
        (-45.6696, 1.354, 1.72916),
        (9.6789, d3, None),
        (26.1667, 4.0, 1.72916),
        (-24.6812, 1.0, 1.80518),  # 5
        (196.1382, d6, None),
        (41.2393, 3.0, 1.6779),
        (-26.081, d8, None),
        (INF, d9, None),
        (-5.785, 0.8166, 1.7847),  # 10
        (-8.9533, 0.7144, None),
        (-20.5891, 1.5, 1.7859),
        (-7.7818, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-19")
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
lens = build(table, epd=epd, angle=34.15)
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
