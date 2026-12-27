"""USRE46066E/example-2: miniature camera lens, 5 elements, 3.77 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.77 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.493, 0.556, (1.5346, 56)),  # 1: stop
    (14.784, 0.056, None),
    (4.729, 0.3, (1.6142, 25.6)),
    (2.007, 0.397, None),
    (108.743, 0.421, (1.5346, 56)),  # 5
    (-14.924, 0.476, None),
    (-5.091, 0.36, (1.5346, 56)),
    (-5.369, 0.05, None),
    (1.418, 0.698, (1.5346, 56)),
    (1.165, 0.23, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.678, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.255e-03, -4.129e-02, 1.132e-01, -1.049e-01, 0.0, 0.0, 0.0),
    2: (0.0, -2.825e-01, 7.723e-01, -9.44e-01, 3.726e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.734e-01, 1.044e+00, -1.323e+00, 6.032e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.717e-01, 5.707e-01, -6.998e-01, 3.844e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.054e-01, 1.713e-01, -1.914e-01, 1.958e-01, -3.96e-02, -7.774e-02, 7.858e-02),
    6: (0.0, -1.524e-01, 7.643e-02, -2.748e-01, 4.993e-01, -4.129e-01, 1.599e-01, -1.368e-02),
    7: (0.0, 3.64e-01, -4.616e-01, 3.053e-01, -1.136e-01, -4.529e-03, 1.468e-02, -2.504e-03),
    8: (0.0, 7.91e-02, 3.361e-02, -7.125e-02, 3.114e-02, -7.641e-03, 1.611e-03, -2.105e-04),
    9: (-1.185, -4.504e-01, 2.282e-01, -5.422e-02, 2.221e-03, 1.447e-03, -1.663e-04, -1.361e-05),
    10: (-3.044, -2.102e-01, 1.146e-01, -4.589e-02, 1.134e-02, -1.666e-03, 1.401e-04, -6.063e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46066E/example-2")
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
