"""Zoom lens for a 35 mm camera, 11 elements, 35.9 to 102.8 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d21
    1: (0.87, 35.9, 3.49, 40.466),
    2: (13.24, 22.66, 7.87, 42.4525),
    3: (41.8, 0.78, 25.55, 40.3527),
}


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (126.272, 1.5, 1.80518),  # 1
        (63.291, 5.56, 1.816),
        (INF, d3, None),
        (187.195, 1.2, 1.863),
        (20.714, 6.4, None),  # 5
        (-70.881, 1.4, 1.618),
        (173.471, 0.1, None),
        (36.076, 3.8, 1.7552),
        (4990.77, d9, None),
        (32.512, 3.74, 1.757),  # 10
        (635.16, 4.36, None),
        (21.826, 3.74, 1.6968),
        (58.608, 1.87, None),
        (-110.51, 3.74, 1.8466),
        (20.069, 2.49, None),  # 15
        (121.643, 3.12, 1.62588),
        (-29.877, d17, None),
        (47.529, 2.5, 1.6206),
        (488.77, 1.0, None),
        (-376.05, 1.5, 1.61762),  # 20
        (52.751, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-4")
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
