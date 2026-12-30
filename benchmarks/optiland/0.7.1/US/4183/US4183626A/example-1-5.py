"""Telephoto lens, 9 elements, 1000 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (574.378, 15.874, 1.56384),  # 1
    (-4226.62, 0.937, None),
    (346.447, 23.2, 1.56384),
    (-1149.73, 11.013, 1.55115),
    (417.488, 0.937, None),  # 5
    (263.895, 21.002, 1.56384),
    (-797.303, 10.31, 1.55115),
    (379.144, 72.279, None),
    (-14527.902, 12.943, 1.6405),
    (-210.254, 8.904, 1.6134),  # 10
    (211.793, 158.036, None),
    (-1393.439, 10.257, 1.51112),
    (487.395, 24.421, 1.68273),
    (-656.613, 591.834, None),
    (INF, 6.105, 1.52249),  # 15
    (INF, 0.02488298, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4183626A/example-1-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
