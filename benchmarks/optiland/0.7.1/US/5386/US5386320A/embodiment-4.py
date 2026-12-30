"""Zoom lens, 13 elements, 21 to 35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d14, d26
    1: (7.5, 1.5, 21.372, 36.94233),
    2: (9.67857, 5.349, 9.396, 45.054832),
    3: (12.5, 1.5, 4.782, 53.540206),
}


def rows(d8, d14, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (97.1844, 3.8, 1.883),  # 1
        (215.7766, 0.1, None),
        (50.2047, 1.7, 1.7865),
        (19.6623, 7.1994, None),
        (46.4736, 1.7, 1.863),  # 5
        (24.6785, 2.4561, None),
        (23.217, 3.2571, 1.56907),
        (36.6405, d8, None),
        (61.9348, 1.7, 1.6968),
        (23.0302, 3.3336, None),  # 10
        (428.9358, 1.7, 1.755),
        (58.7548, 1.93, None),
        (32.0759, 4.9938, 1.74),
        (156.5435, d14, None),
        (INF, 1.0, None),  # 15
        (106.1486, 3.1855, 1.6583),
        (-62.7322, 0.1, None),
        (22.7957, 8.1769, 1.58313),
        (-137.6814, 1.8502, None),
        (-52.9895, 8.3404, 1.874),  # 20
        (25.4751, 1.8087, None),
        (113.135, 3.4055, 1.603),
        (-31.0102, 0.1, None),
        (434.7946, 4.974, 1.60311),
        (-17.9517, 1.2, 1.834),  # 25
        (-38.1831, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US5386320A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
lens = build(table, epd=epd, angle=46.9)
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
