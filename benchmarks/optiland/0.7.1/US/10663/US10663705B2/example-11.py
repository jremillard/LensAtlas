"""US10663705B2/example-11: camera lens, 13 elements, 14.43 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 14.43 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.0, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (20.802, 1.5, (1.497, 81.61)),
    (13.402, 4.91, None),
    (37.068, 5.17, (2.001, 29.14)),  # 5
    (-39.405, 1.04, (1.72916, 54.68)),
    (18.277, 5.82, None),
    (-13.946, 1.2, (1.85478, 24.8)),
    (56.512, 5.37, (1.72916, 54.68)),
    (-22.225, 0.4, None),  # 10
    (260.055, 4.5, (2.001, 29.14)),
    (-28.48, 0.4, None),
    (38.666, 5.75, (1.72916, 54.68)),
    (-27.911, 1.2, (2.001, 29.14)),
    (-110.215, 1.0, None),  # 15
    (INF, 4.1, None),  # 16: stop
    (51.126, 1.2, (1.88202, 37.22)),
    (20.989, 10.16, None),
    (39.897, 7.31, (1.497, 81.61)),
    (-17.627, 0.2, None),  # 20
    (-24.28, 1.0, (1.84666, 23.78)),
    (-40.202, 2.1, None),
    (42.775, 3.33, (1.72916, 54.68)),
    (-701.792, 11.0, None),
    (INF, 4.0, (1.51633, 64.14)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.08846e-05, -6.3923e-07, 1.13258e-09),
    4: (0.0, 9.92883e-05, -6.83159e-07, -4.3242e-10),
    17: (0.0, -8.41322e-06, 1.44375e-07, -3.49169e-10),
    18: (0.0, -6.1447e-06, 1.2223e-07, 3.8484e-12),
    19: (0.0, 3.94883e-07, 1.27238e-08, -1.35175e-10),
    20: (0.0, 2.80722e-05, 1.95944e-08, -4.00034e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-11")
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
