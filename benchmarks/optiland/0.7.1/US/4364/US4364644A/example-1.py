"""US4364644A/example-1: camera lens, 8 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 1.2

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -1.172337e-07, 6.303928e-11, -6.621355e-14, 2.08995e-17),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (108.673, 8.682, (1.804, 46.6)),  # 1
    (416.217, 0.291, None),
    (78.3267, 22.87, (1.744, 44.7)),
    (384.362, 3.992, (1.63636, 35.4)),
    (41.6885, 15.0, None),  # 5
    (INF, 15.851, None),  # 6: stop
    (-37.8277, 2.326, (1.80518, 25.4)),
    (720.81, 17.328, (1.816, 46.6)),
    (-64.003, 0.291, None),
    (-316.428, 7.752, (1.883, 40.8)),  # 10
    (-85.8858, 0.194, None),
    (1219.053, 6.492, (1.7725, 49.6)),
    (-158.904, 0.388, None),
    (745.854, 3.488, (1.62299, 58.2)),
    (-1221.648, 71.2713, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4364644A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
