"""US20030223122A1/embodiment-4: camera lens, 12 elements, 77.25 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 77.25 / 4.6

ASPHERES = {  # surface: conic constant, A4, A6, A8
    19: (0.0, 7.8128e-06, 1.3296e-09, 7.7529e-12),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (73.915, 5.76, (1.51633, 64.1)),  # 1
    (532.171, 0.1, None),
    (89.348, 1.6, (1.80518, 25.4)),
    (54.347, 1.23, None),
    (67.132, 6.37, (1.51633, 64.1)),  # 5
    (-2630.845, 2.85, None),
    (-442.085, 1.2, (1.734, 51.5)),
    (18.713, 4.76, (1.80518, 25.4)),
    (55.149, 2.75, None),
    (-52.066, 1.0, (1.8061, 40.9)),  # 10
    (187.704, 29.05, None),
    (INF, 0.0, None),  # 12: stop
    (34.305, 4.75, (1.48749, 70.2)),
    (-120.745, 0.1, None),
    (28.015, 5.29, (1.51633, 64.1)),  # 15
    (-135.711, 1.1, (1.80518, 25.4)),
    (55.039, 1.23, None),
    (65.753, 2.0, (1.52538, 56.3)),
    (80.111, 21.12, None),
    (47.926, 3.2, (1.64769, 33.8)),  # 20
    (-47.926, 4.64, None),
    (-25.014, 1.1, (1.804, 46.6)),
    (252.943, 58.3057, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20030223122A1/embodiment-4")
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
