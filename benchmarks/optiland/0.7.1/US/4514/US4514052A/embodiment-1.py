"""US4514052A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: conic constant, A4, A6, A8
    3: (0.0, -1.129681e-07, -1.817826e-11, 6.096011e-15),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (83.157, 11.982, (1.7885, 45.68)),  # 1
    (281.998, 0.398, None),
    (79.065, 15.219, (1.744, 44.93)),
    (336.229, 5.667, (1.6398, 34.55)),
    (39.365, 16.0, None),  # 5
    (INF, 17.501, None),  # 6: stop
    (-36.255, 3.779, (1.733, 28.24)),
    (258.131, 17.728, (1.7725, 49.77)),
    (-57.973, 0.29, None),
    (-356.298, 9.708, (1.7725, 49.77)),  # 10
    (-84.313, 0.29, None),
    (240.134, 6.213, (1.7725, 49.77)),
    (-323.023, 72.2422, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4514052A/embodiment-1")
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
