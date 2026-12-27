"""US10627604B2/example-7: wide-angle lens, 5 elements, 2.73 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 2.73 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-266.505, 0.4, (1.5348, 55.7)),  # 1
    (3.656, 1.228, None),
    (7.667, 0.4, (1.5348, 55.7)),
    (5.11, 6.2, None),
    (5.321, 1.1, (1.5348, 55.7)),  # 5
    (-1.95, -0.355, None),  # 6: stop
    (INF, 0.587, None),
    (-4.695, 1.725, (1.5348, 55.7)),
    (-2.162, 0.1, None),
    (-2.161, 0.297, (1.6503, 21.5)),  # 10
    (76.027, 0.577, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.448, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1518, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.665, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.165, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.396e-02, 1.021e-03, -6.709e-04, -1.225e-04, 0.0, 0.0, 0.0),
    6: (-6.171, 2.032e-02, -1.235e-02, 1.809e-03, -1.639e-04, 0.0, 0.0, 0.0),
    8: (0.0, 1.449e-01, -7.772e-02, 3.051e-02, -6.145e-03, -6.294e-04, 5.731e-04, -8.187e-05),
    9: (-9.359, -2.249e-02, -1.723e-02, 8.103e-03, 4.484e-03, -4.543e-03, 1.317e-03, -1.345e-04),
    10: (0.0, 8.884e-02, -7.456e-02, 3.918e-02, -3.89e-03, -3.951e-03, 1.404e-03, -1.348e-04),
    11: (0.0, 2.771e-02, 9.635e-03, -1.942e-02, 1.547e-02, -5.114e-03, 4.335e-04, 5.474e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10627604B2/example-7")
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
