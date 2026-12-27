"""US10627604B2/example-1: wide-angle lens, 5 elements, 2.43 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.43 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.06, 0.4, (1.5348, 55.7)),  # 1
    (2.917, 1.749, None),
    (3.934, 0.4, (1.5348, 55.7)),
    (3.23, 1.588, None),
    (-3.869, 3.046, (1.5348, 55.7)),  # 5
    (-2.79, 0.657, None),  # 6: stop
    (INF, 1.286, None),
    (4.109, 1.865, (1.5348, 55.7)),
    (-1.842, 0.099, None),
    (-2.181, 0.361, (1.6503, 21.5)),  # 10
    (-16.332, 0.577, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.06077, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.3416, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.8349, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.7373, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -6.169e-04, -2.988e-04, 1.362e-04, -8.131e-06, 0.0, 0.0, 0.0),
    6: (0.3644, 1.125e-02, 2.431e-03, -7.189e-04, 1.287e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.125e-02, 7.094e-03, -6.34e-03, 1.909e-03, -1.614e-04, -6.317e-05, 1.131e-05),
    9: (-6.152, -8.394e-02, 6.45e-02, -3.376e-02, 1.074e-02, -1.9e-03, 1.481e-04, -1.685e-06),
    10: (0.0, -2.815e-02, 4.025e-02, -1.022e-02, -8.004e-04, 1.492e-03, -3.757e-04, 3.218e-05),
    11: (0.0, -3.249e-02, 3.221e-02, -8.012e-03, 9.924e-04, 1.974e-05, 4.342e-05, -1.2e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10627604B2/example-1")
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
