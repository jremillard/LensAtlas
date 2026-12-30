"""Zoom lens, 11 elements, 28.98 to 77.5 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d21
    1: (0.78, 17.85, 21.91, 42.182095),
    2: (11.68, 6.95, 12.33, 51.759075),
    3: (17.66, 0.97, 2.43, 61.665844),
}


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (42.227, 1.39, 1.84666),  # 1
        (33.485, 7.28, 1.6968),
        (208.25, d3, None),
        (131.553, 1.2, 1.883),
        (17.279, 7.02, None),  # 5
        (-76.95, 1.19, 1.816),
        (42.13, 0.1, None),
        (30.339, 4.0, 1.80518),
        (-2221.231, d9, None),
        (73.84, 3.84, 1.744),  # 10
        (-248.553, d11, None),
        (49.7, 1.61, 1.816),
        (245.0, 0.16, None),
        (35.991, 2.92, 1.7725),
        (-146.696, 1.14, None),  # 15
        (-57.377, 11.02, 1.80518),
        (27.625, 3.41, None),
        (-65.656, 2.34, 1.841),
        (-32.889, 0.1, None),
        (-106.721, 2.32, 1.816),  # 20
        (-46.694, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4240700A/example-5")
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
