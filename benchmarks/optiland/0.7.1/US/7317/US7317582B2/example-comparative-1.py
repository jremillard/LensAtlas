"""Zoom projection lens, 13 elements, 55.87 to 92.5 mm, f/2.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d27, d29
    1: (6.7, 26.63, 10.56, 3.537451),
    2: (30.55, 3.83, 16.29, 2.97499),
}


def rows(d4, d10, d27, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (95.131, 3.0, 1.78472),  # 1
        (56.899, 2.0, None),
        (63.005, 10.9, 1.6968),
        (-338.163, d4, None),
        (796.702, 1.6, 1.497),  # 5
        (29.716, 9.8, None),
        (-45.343, 1.3, 1.497),
        (72.031, 0.2, None),
        (54.448, 2.5, 1.7495),
        (390.826, d10, None),  # 10
        (INF, 17.7, None),
        (-28.802, 11.9, 1.5168),
        (-36.578, 1.6, None),
        (66.302, 13.5, 1.497),
        (-79.659, 0.6, None),  # 15
        (73.506, 8.6, 1.497),
        (-3758.63, 3.6, None),
        (-80.693, 3.2, 1.8042),
        (-2013.269, 17.6, None),
        (102.089, 3.7, 1.7725),  # 20
        (50.32, 4.3, None),
        (114.274, 11.1, 1.4565),
        (-57.604, 2.6, None),
        (-46.139, 3.7, 1.834),
        (-78.213, 0.3, None),  # 25
        (108.833, 12.9, 1.4565),
        (-87.624, d27, None),
        (INF, 88.0, 1.5168),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7317582B2/example-comparative-1")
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
print(json.dumps(out))
