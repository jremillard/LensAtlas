"""US11347030B2/table-31: miniature camera lens, 7 elements, 3.401 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 3.401 / 1.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.893, 0.301, (1.545, 56)),  # 1
    (-20.15, -0.072, None),  # 2: stop
    (INF, 0.156, None),
    (-15.153, 0.47, (1.545, 56)),
    (-2.755, 0.05, None),  # 5
    (2.749, 0.282, (1.671, 19.5)),
    (2.008, 0.367, None),
    (-12.915, 0.826, (1.545, 56)),
    (-3.41, 0.169, None),
    (-1.554, 0.361, (1.671, 19.5)),  # 10
    (-2.702, 0.05, None),
    (2.178, 0.566, (1.545, 56)),
    (7.664, 0.258, None),
    (1.112, 0.439, (1.545, 56)),
    (0.881, 0.5, None),  # 15
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.65, None),
    (INF, -0.023479, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -8.54874e-02, -2.92135e-03, -3.23911e-02, 3.41242e-02, -8.18398e-03, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -1.29422e-01, 1.65093e-02, 4.88389e-02, -4.11291e-02, 1.35679e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -4.96919e-02, -8.55566e-03, 8.24493e-02, -7.803e-02, 2.26991e-02, -4.86829e-03, 7.04683e-13, 0.0, 0.0),
    5: (0.0, -4.97829e-03, -2.87222e-02, 1.54703e-02, -8.8293e-03, -3.46007e-03, -7.69854e-04, 5.55645e-04, 0.0, 0.0),
    6: (0.0, -1.20944e-01, 1.37811e-02, -1.82004e-02, 1.08938e-02, -5.61416e-03, -1.54022e-03, -2.90552e-04, 0.0, 0.0),
    7: (0.0, -1.37693e-01, 2.44784e-02, -2.74661e-02, 1.73582e-02, -1.19012e-02, 3.80138e-03, 1.19506e-05, 0.0, 0.0),
    8: (0.0, -2.23939e-02, -5.54065e-03, -9.66051e-03, -4.75993e-03, 4.47867e-03, 3.7065e-04, 1.0127e-05, 0.0, 0.0),
    9: (0.0, -1.39867e-01, 1.03517e-01, -1.05067e-01, 8.15255e-02, -3.68732e-02, 6.51606e-03, 1.93153e-05, 0.0, 0.0),
    10: (0.0, -1.2423e-01, 3.34553e-01, -3.48613e-01, 2.55101e-01, -1.06193e-01, 1.99169e-02, -6.87339e-04, 0.0, 0.0),
    11: (0.0, -1.66946e-01, 2.03674e-01, -1.36071e-01, 6.36438e-02, -1.58712e-02, 9.73536e-04, 2.05965e-04, 0.0, 0.0),
    12: (0.0, 3.91676e-02, -1.15821e-01, 1.06102e-01, -8.8704e-02, 5.43856e-02, -2.22572e-02, 5.6958e-03, -8.23279e-04, 5.10427e-05),
    13: (0.0, 2.42652e-01, -2.28507e-01, 1.15685e-01, -4.03913e-02, 9.83342e-03, -1.64155e-03, 1.80004e-04, -1.16281e-05, 3.30815e-07),
    14: (-1.0, -2.35121e-01, 3.70422e-02, 5.00077e-03, -5.02644e-03, 1.73785e-03, -3.40303e-04, 3.81534e-05, -2.27502e-06, 5.59302e-08),
    15: (-1.0, -3.16279e-01, 1.25385e-01, -3.94052e-02, 8.58115e-03, -1.13335e-03, 7.46468e-05, -4.81599e-07, -2.09744e-07, 8.12967e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11347030B2/table-31")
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
