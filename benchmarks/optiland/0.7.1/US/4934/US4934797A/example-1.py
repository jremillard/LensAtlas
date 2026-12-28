"""US4934797A/example-1: camera lens, 12 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 100 / 2

ASPHERES = {  # surface: conic constant, A4
    15: (0.0, -8.63e-07),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (1270.22, 11.89, (1.6968, 55.5)),  # 1
    (11749.505, 0.41, None),
    (280.53, 7.15, (1.8061, 40.9)),
    (91.556, 30.52, None),
    (746.731, 13.29, (1.72916, 54.7)),  # 5
    (-746.731, 16.35, None),
    (226.247, 5.31, (1.7432, 49.3)),
    (84.478, 49.62, None),
    (125.329, 31.03, (1.80518, 25.4)),
    (-540.04, 10.21, None),  # 10
    (-3437.1, 29.13, (1.7432, 49.3)),
    (-66.836, 6.53, (1.80518, 25.4)),
    (-130.204, 12.66, None),
    (INF, 5.72, None),  # 14: stop
    (-115.891, 0.41, (1.5201, 50.8)),  # 15
    (-115.891, 8.17, (1.78472, 25.7)),
    (219.01, 10.56, None),
    (-302.042, 6.12, (1.80518, 25.4)),
    (285.971, 25.85, (1.7725, 49.6)),
    (-107.758, 0.41, None),  # 20
    (-219.73, 17.14, (1.6968, 55.5)),
    (-101.248, 149.8647, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4934797A/example-1")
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
