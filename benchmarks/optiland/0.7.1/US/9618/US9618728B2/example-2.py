"""US9618728B2/example-2: camera lens, 13 elements, 49.86 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 49.86 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (319.8036, 1.26, (1.80809, 22.76)),  # 1
    (23.3772, 5.9, (1.497, 81.54)),
    (-51.1372, 0.1, None),
    (24.4472, 4.0, (1.80139, 45.45)),
    (-174.0567, 1.6, None),  # 5
    (-77.7001, 1.1, (1.83441, 37.28)),
    (20.0, 2.44, None),
    (-49.7917, 0.94, (1.5168, 64.2)),
    (26.1729, 2.3, (2.00272, 19.32)),
    (68.7991, 9.0, None),  # 10
    (99.5677, 3.15, (2.00069, 25.46)),
    (-55.5067, 2.87, None),
    (INF, 16.09, None),  # 13: stop
    (-105.5167, 2.1, (2.001, 29.13)),
    (-49.7055, 0.1, None),  # 15
    (93.5226, 3.51, (1.72916, 54.68)),
    (-21.3233, 0.95, (1.84666, 23.78)),
    (31.9888, 1.5, None),
    (39.7142, 3.07, (2.001, 29.13)),
    (-77.2366, 1.7, None),  # 20
    (-84.7104, 1.0, (1.92286, 20.88)),
    (40.9693, 1.87, None),
    (50.6481, 2.02, (1.84666, 23.78)),
    (200.0001, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),  # 25
    (INF, 24.54, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (-0.37286725, -1.3100965e-05, 2.9799344e-06, -6.4803649e-07, 3.0015874e-08, 1.6641095e-09, -9.7963045e-11, -6.3898804e-12, -2.2118781e-13, -1.4908567e-14, 1.4562963e-14, -1.3443413e-15, -9.692044e-17, 2.6235676e-17, -1.2303149e-18),
    7: (-0.18577577, -2.8440507e-05, 6.6484074e-06, -1.7128775e-06, -3.618903e-09, 1.046102e-08, 5.5471006e-10, -3.8544674e-11, -9.001881e-12, -7.4316217e-13, 1.1154343e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618728B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
