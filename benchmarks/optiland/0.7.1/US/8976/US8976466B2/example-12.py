"""US8976466B2/example-12: miniature camera lens, 5 elements, 3.76 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (2.439, 0.81, (1.74617, 45.3)),
    (-5.621, 0.04, None),
    (-12.53, 0.3, (1.61417, 25.64)),
    (1.767, 0.23, None),  # 5
    (3.735, 0.64, (1.53463, 56.22)),
    (-13.818, 0.47, None),
    (-2.04, 0.5, (1.53463, 56.22)),
    (-0.967, 0.37, None),
    (-14.358, 0.37, (1.53463, 56.22)),  # 10
    (1.457, 0.5, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.237, 1.05484e-02, -2.17607e-02, 1.62041e-02, 4.95316e-05, -4.72862e-03),
    3: (-98.818, 3.37599e-02, -2.30946e-02, 6.82769e-03, 4.00313e-04, -5.60391e-03),
    4: (-568.257, 4.74259e-03, 8.16027e-02, -8.12718e-02, 1.06371e-02, 0.0),
    5: (-0.237, -1.31665e-01, 2.01478e-01, -1.51153e-01, 3.63871e-02, 0.0),
    6: (-27.435, 1.73857e-02, -3.86212e-02, 5.89868e-02, -1.92251e-02, 0.0),
    7: (-977.799, -3.68218e-02, 2.84357e-02, -6.29095e-02, 2.72274e-02, 0.0),
    8: (-0.361, 5.5002e-03, 6.83472e-02, -5.88042e-02, 1.02686e-02, -9.37373e-04),
    9: (-2.465, -8.02901e-03, 5.67621e-03, 2.12475e-02, -8.44724e-03, 6.87828e-04),
    10: (-631.392, -4.27937e-02, -3.35402e-03, 3.61575e-03, -2.62999e-04, -2.38278e-05),
    11: (-9.13, -5.81541e-02, 1.60587e-02, -4.15231e-03, 5.66259e-04, -3.2369e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976466B2/example-12")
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
