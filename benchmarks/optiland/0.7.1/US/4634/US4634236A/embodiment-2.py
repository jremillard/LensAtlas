"""Zoom lens for a 35 mm camera, 11 elements, 28.8 to 82.5 mm, f/3.5 to 4.5. Optiland 0.7.1.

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
    1: (0.97, 26.96, 2.82, 40.1955),
    2: (16.1, 11.83, 16.81, 41.3594),
    3: (26.83, 1.1, 36.76, 42.1827),
}


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (83.428, 1.5, 1.80518),  # 1
        (59.556, 6.3, 1.816),
        (501.94, d3, None),
        (76.595, 1.2, 1.8205),
        (16.532, 7.38, None),  # 5
        (-187.25, 1.0, 1.63854),
        (41.542, 1.18, None),
        (27.474, 3.3, 1.80518),
        (104.628, d9, None),
        (29.811, 2.99, 1.7545),  # 10
        (813.69, 2.33, None),
        (18.961, 2.8, 1.6968),
        (31.875, 1.45, None),
        (-102.772, 2.91, 1.84666),
        (20.01, 2.2, None),  # 15
        (79.388, 3.3, 1.61293),
        (-25.768, d17, None),
        (84.829, 2.5, 1.66755),
        (-5051.357, 0.79, None),
        (356.278, 1.5, 1.62588),  # 20
        (166.333, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634236A/embodiment-2")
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
