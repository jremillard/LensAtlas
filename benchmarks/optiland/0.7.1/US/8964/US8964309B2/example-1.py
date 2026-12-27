"""US8964309B2/example-1: miniature camera lens, 5 elements, 3.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.669, 0.51, (1.53463, 56.22)),
    (-27.811, 0.07, None),
    (11.801, 0.29, (1.61417, 25.64)),
    (2.16, 0.31, None),  # 5
    (2.422, 0.35, (1.53463, 56.22)),
    (3.042, 0.52, None),
    (-2.671, 0.6, (1.53463, 56.22)),
    (-0.909, 0.12, None),
    (-31.972, 0.67, (1.53463, 56.22)),  # 10
    (1.21, 0.64, None),
    (INF, 0.26, (1.51633, 64.14)),
    (INF, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.631, 2.05834e-02, -7.35673e-02, 1.12045e-01, -1.3054e-01, 0.0, 0.0),
    3: (1.0, -9.3374e-02, 2.45901e-01, -4.49784e-01, 1.9514e-01, 0.0, 0.0),
    4: (-501.082, -1.22336e-01, 4.62279e-01, -7.30892e-01, 4.11977e-01, 0.0, 0.0),
    5: (-16.322, 5.18777e-02, 1.40176e-01, -1.73096e-01, 2.48997e-02, 6.15146e-02, 0.0),
    6: (-22.814, 2.78876e-02, -1.30236e-01, 1.05848e-01, -3.56783e-02, 0.0, 0.0),
    7: (-3.892, -3.88629e-02, -4.23099e-03, -2.70217e-02, 2.38943e-02, 0.0, 0.0),
    8: (-0.03, -4.61816e-03, 7.10804e-02, -1.35555e-02, -3.41211e-02, 1.42784e-02, 0.0),
    9: (-3.219, -9.29026e-02, 7.40535e-02, 2.35225e-02, -2.46308e-02, 4.16669e-03, 0.0),
    10: (-120.055, -3.76799e-02, 1.61016e-02, -1.38734e-03, -2.37327e-04, 3.89792e-05, -1.48123e-06),
    11: (-8.029, -6.00807e-02, 2.05355e-02, -5.25042e-03, 7.62193e-04, -5.19898e-05, 8.77884e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8964309B2/example-1")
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
