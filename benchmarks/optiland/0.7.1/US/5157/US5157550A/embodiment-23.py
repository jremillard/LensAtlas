"""Zoom lens, 9 elements, 7 to 21 mm, f/2. Optiland 0.7.1.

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
    1: (3.5, 22.761, 3.926, 0.8, 11.791187),
    2: (6.0, 7.905, 9.51, 10.072, 11.791222),
    3: (10.5, 0.8, 2.159, 24.528, 11.791183),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.2509e-05, -2.6444e-07, -2.5545e-09),
    15: (0.0, 0.00031173, 9.0524e-06, 1.506e-07),
}  # fmt: skip


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (49.9638, 1.2084, 1.6968),  # 1
        (11.8087, 3.8, None),
        (-21.1186, 1.2297, 1.6968),
        (-1339.3852, 1.0001, None),
        (-258.5732, 1.8669, 1.80518),  # 5
        (-32.8734, d6, None),
        (38.607, 2.822, 1.72916),
        (-230.6438, d8, None),
        (24.8829, 1.1163, 1.80518),
        (12.2105, 6.0, 1.6968),  # 10
        (-74.563, d11, None),
        (INF, 2.8, None),
        (-5.3756, 1.3696, 1.72916),
        (-6.2765, 3.7, None),
        (11.3897, 0.8, 1.7847),  # 15
        (5.6137, 0.8, None),
        (8.3643, 2.2, 1.7725),
        (-43.9605, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5157550A/embodiment-23")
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
lens = build(table, epd=epd, angle=30.7)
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
