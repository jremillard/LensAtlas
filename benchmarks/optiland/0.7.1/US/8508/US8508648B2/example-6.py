"""US8508648B2/example-6: miniature camera lens, 4 elements, 3.624 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.624 / 2.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.088, 0.77, (1.5247, 56.2)),
    (24.735, 0.115, None),
    (7.492, 0.28, (1.6142, 26)),
    (3.35, 0.65, None),  # 5
    (-1.195, 0.36, (1.5434, 56)),
    (-1.031, 0.25, None),
    (1.124, 0.56, (1.5247, 56.2)),
    (0.942, 0.5, None),
    (INF, 0.3, (1.51633, 64.1)),  # 10
    (INF, 1.0217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.5268068, 1.962662e-02, -1.203564e-01, 2.038267e-01, -1.63468e-01, 0.0, 0.0, 0.0),
    3: (0.0, -7.715397e-02, -4.575447e-01, 5.105667e-01, -2.44658e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.298323e-01, -8.194405e-01, 8.256134e-01, -2.583833e-01, 0.0, 0.0, 0.0),
    5: (7.347353, -5.543249e-03, -5.892791e-01, 8.334172e-01, -6.20692e-01, 1.716501e-01, 0.0, 0.0),
    6: (-1.831302, 9.883826e-02, -9.617348e-02, -9.233483e-03, 4.983944e-02, 1.43388e-01, -2.41332e-01, 9.355704e-02),
    7: (-0.4775867, -2.335358e-01, 8.144476e-01, -1.12471e+00, 8.024938e-01, -1.16454e-01, -9.578033e-02, 3.04256e-02),
    8: (-10.07348, -1.283652e-01, 9.197427e-02, -5.632697e-02, 2.170959e-02, -4.677104e-03, 4.145128e-04, 0.0),
    9: (-5.418946, -1.303724e-01, 7.997797e-02, -4.336188e-02, 1.546675e-02, -3.526559e-03, 4.627133e-04, -2.743192e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508648B2/example-6")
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
