"""US10663705B2/example-12: camera lens, 13 elements, 14.43 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 14.43 / 1.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.189, 1.5, (1.48749, 70.23)),  # 1
    (17.473, 4.0, None),
    (26.555, 1.5, (1.497, 81.61)),
    (15.21, 3.35, None),
    (30.129, 5.81, (2.001, 29.14)),  # 5
    (-44.429, 1.07, (1.72916, 54.68)),
    (17.095, 6.03, None),
    (-15.452, 1.2, (1.85478, 24.8)),
    (56.088, 5.72, (1.72916, 54.68)),
    (-23.325, 0.4, None),  # 10
    (118.596, 5.56, (2.001, 29.14)),
    (-33.444, 1.98, None),
    (39.762, 5.92, (1.72916, 54.68)),
    (-23.721, 1.2, (2.001, 29.14)),
    (-99.801, 1.0, None),  # 15
    (INF, 4.16, None),  # 16: stop
    (140.297, 1.2, (1.9027, 31)),
    (24.809, 8.91, None),
    (106.523, 2.92, (1.59201, 67.02)),
    (-47.722, 0.2, None),  # 20
    (42.783, 5.04, (1.497, 81.61)),
    (-22.9, 2.26, None),
    (-103.544, 2.21, (1.84666, 23.78)),
    (-205.872, 11.01, None),
    (INF, 4.0, (1.51633, 64.14)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.40184e-06, -1.98217e-07, 3.31395e-10),
    4: (0.0, 3.4091e-06, -2.73377e-07, -2.15265e-10),
    17: (0.0, -1.24456e-05, 2.39814e-07, -3.03332e-10),
    18: (0.0, -1.01208e-05, 2.14397e-07, 4.79603e-11),
    19: (0.0, 2.52849e-05, 7.79603e-09, -3.47965e-10),
    20: (0.0, 4.88603e-05, 9.22061e-08, -4.91683e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-12")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
