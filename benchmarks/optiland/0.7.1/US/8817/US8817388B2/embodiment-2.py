"""Miniature camera lens, 4 elements, 3.252 mm, f/2.552. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.139384, 0.00641428, 0.218943, -0.952083, 2.21967, -1.86435, 0.0),
    2: (96.3703, 0.20992, -0.384463, 0.934466, -2.48837, 2.03905, 0.0),
    3: (-626.914, 0.247631, -0.275693, -0.431773, -0.445491, 4.65867, -8.01806),
    4: (8.96736, 0.330417, -0.257023, -1.15051, 4.99831, -7.40833, 4.07362),
    5: (4.01032, -0.0585947, 0.0582921, -0.494994, 1.21756, -0.880821, 0.0),
    6: (-4.02607, -0.496367, 0.775462, -1.08628, 0.879966, -0.271666, 0.0),
    7: (-104.158, -0.244118, 0.218004, -0.0820733, 0.0154752, -0.00126804, 6.81234e-06),
    8: (-11.2046, -0.173447, 0.101047, -0.0448157, 0.0107604, -0.00101832, -1.75951e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.159, 0.509, 1.544),  # 1
    (-16.447, 0.103, None),
    (-7.686, 0.26, 1.635),
    (2.963, 0.564, None),
    (-1.955, 0.731, 1.544),  # 5
    (-0.701, 0.151, None),
    (-3.911, 0.391, 1.531),
    (1.128, 0.547, None),
    (INF, 0.3, 1.517),
    (INF, 0.3, None),  # 10
    (INF, -0.00618, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817388B2/embodiment-2")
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
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
