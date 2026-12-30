"""Endoscope objective, 11 elements, 1 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.094982, 0.0029303, 9.4836e-05, 0.0),
    14: (0.0, 0.0, -0.015782, 0.0005701, -0.00062758),
    22: (0.0, 0.0, 0.0041262, -3.2732e-06, -9.4554e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.202, 1.8061),  # 1
    (1.4616, 1.2615, None),
    (-13.4981, 0.3505, 1.883),
    (2.9393, 1.3078, None),
    (-40.1282, 1.2811, 1.60717),  # 5
    (-3.0037, 1.3906, None),
    (-34.4369, 1.2036, 1.497),
    (-2.0586, 0.2105, None),
    (INF, 0.3601, None),
    (-1.6992, 0.2223, 1.7725),  # 10
    (1.2067, 1.0362, 1.6727),
    (-6.2799, 0.6948, None),
    (-9.3087, 0.9763, 1.56384),
    (-3.4161, 0.1347, None),
    (INF, 0.3367, 1.51633),  # 15
    (INF, 0.8081, None),
    (-17.4362, 0.9428, 1.53256),
    (-2.4312, 0.3367, 1.84666),
    (-5.0008, 0.0673, None),
    (6.5728, 1.064, 1.72916),  # 20
    (-4.3771, 0.3367, 1.72825),
    (-15.403, 0.9966, None),
    (INF, 1.7306, 1.54869),
    (INF, 1.0101, 1.51633),
    (INF, 5.1973, 1.695),  # 25
    (INF, 0.0013, None),
    (INF, 0.7286, 1.695),
    (INF, 0.0011, None),
    (INF, 0.3367, 1.51633),
    (INF, -0.1815504, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-18")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
