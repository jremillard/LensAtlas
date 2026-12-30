"""Zoom lens, 10 elements, 28.98 to 77.3 mm, f/3.45 to 5.88. Optiland 0.7.1.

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

POSITIONS = {  # d8, d17, d21
    1: (33.68, 3.26, 37.729205),
    2: (11.92, 18.14, 37.716728),
    3: (1.33, 37.46, 37.679139),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (91.149, 2.84, 1.58913),  # 1
        (231.012, 0.15, None),
        (48.7, 1.5, 1.70154),
        (17.487, 10.45, None),
        (-71.531, 1.3, 1.6296),  # 5
        (44.903, 0.0, None),
        (29.443, 4.29, 1.74753),
        (147.99, d8, None),
        (30.165, 2.93, 1.63754),
        (-112.228, 1.05, None),  # 10
        (INF, 0.0, None),
        (21.225, 2.48, 1.63258),
        (70.613, 0.96, None),
        (-129.15, 7.89, 1.74217),
        (16.579, 1.13, None),  # 15
        (43.86, 2.38, 1.56771),
        (-38.611, d17, None),
        (-46.91, 1.3, 1.66533),
        (91.756, 1.2, None),
        (412.132, 3.46, 1.65268),  # 20
        (-36.343, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5899585A/example-4")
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
