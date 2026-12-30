"""Zoom lens, 17 elements, 7.72 to 116.38 mm, f/1.85 to 2.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d18, d36
    1: (1.5058, 68.739, 1.8427, 0.999638),
    2: (46.2454, 19.5171, 6.3371, 1.022741),
    3: (67.5138, 3.5886, 0.9995, 1.005547),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (5574.748, 1.45, 1.83481),  # 1
        (71.981, 9.69, 1.603),
        (-369.658, 0.5, None),
        (84.831, 7.76, 1.43875),
        (-488.643, 0.5, None),  # 5
        (69.369, 5.84, 1.497),
        (278.985, d7, None),
        (124.541, 1.2, 1.90366),
        (16.678, 4.64, None),
        (-76.305, 1.2, 1.58144),  # 10
        (112.282, 0.5, None),
        (23.666, 2.59, 1.92286),
        (210.594, 1.55, None),
        (-62.644, 1.2, 1.651),
        (40.928, d15, None),  # 15
        (-25.994, 1.2, 1.60562),
        (32.909, 1.94, 1.92286),
        (78.086, d18, None),
        (INF, 0.5, None),
        (INF, 0.8, 1.51633),  # 20
        (INF, 0.5, None),
        (15968.756, 3.01, 1.497),
        (-28.638, 0.5, None),
        (67.715, 3.23, 1.497),
        (-40.576, 0.5, None),  # 25
        (31.655, 4.33, 1.497),
        (-30.003, 1.2, 1.834),
        (175.368, 1.25, None),
        (16.877, 3.07, 1.497),
        (46.081, 11.49, None),  # 30
        (20.838, 2.1, 1.72047),
        (8.912, 5.44, None),
        (12.096, 3.48, 1.497),
        (-76.518, 11.11, None),
        (INF, 2.7, 1.49782),  # 35
        (INF, d36, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9329367B2/example-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
