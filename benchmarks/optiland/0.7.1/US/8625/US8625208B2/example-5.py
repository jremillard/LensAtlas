"""US8625208B2/example-5: miniature camera lens, 5 elements, 4.09 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.09 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (1.699, 0.58, (1.53368, 55.9)),
    (-7.058, 0.07, None),
    (11.931, 0.42, (1.6142, 25.59)),
    (1.752, 0.46, None),  # 5
    (25.807, 0.62, (1.54455, 55.96)),
    (-5.266, 0.33, None),
    (-3.753, 0.49, (1.54455, 55.96)),
    (-1.189, 0.51, None),
    (-0.978, 0.33, (1.53368, 55.9)),  # 10
    (-7.49, 0.31, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.247, 4.94043e-03, -1.31594e-02, 2.42854e-02, 0.0, 0.0, 0.0),
    3: (-167.249, 5.08501e-02, -4.23782e-02, 4.40312e-02, 0.0, 0.0, 0.0),
    4: (1.003, 3.0759e-02, -7.67965e-02, 4.99489e-02, -1.10357e-02, 0.0, 0.0),
    5: (1.199, -7.86092e-02, 3.22268e-02, -3.41315e-02, 6.66634e-03, 0.0, 0.0),
    6: (0.0, -2.24071e-02, -3.31777e-02, 5.00376e-02, -1.17495e-02, 0.0, 0.0),
    7: (3.572, -1.23349e-03, -5.67e-02, -1.22393e-02, 1.80614e-02, 0.0, 0.0),
    8: (-0.144, -8.27357e-02, 9.56499e-02, -1.07545e-01, 3.4754e-02, -1.96085e-03, 0.0),
    9: (-0.549, 2.51205e-02, 7.11776e-02, -1.90008e-02, 2.15991e-03, 2.98213e-04, 0.0),
    10: (-1.967, 4.26754e-02, -9.40301e-03, 1.2021e-03, 2.45029e-04, -5.47881e-05, -8.08223e-07),
    11: (-254.86, -2.31454e-02, 1.98267e-03, -9.1068e-04, 5.45014e-05, 1.5433e-05, -2.59768e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8625208B2/example-5")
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
