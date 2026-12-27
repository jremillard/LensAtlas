"""US9285568B2/example-3: miniature camera lens, 6 elements, 3.707 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.707 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.567, 0.334, (1.5346, 56.27)),  # 1: stop
    (4.576, 0.1, None),
    (8.009, 0.36, (1.5346, 56.27)),
    (-12.74, 0.134, None),
    (-17.909, 0.355, (1.6349, 23.89)),  # 5
    (4.666, 0.4, None),
    (10.252, 0.4, (1.6349, 23.89)),
    (4.552, 0.22, None),
    (3.193, 0.533, (1.5346, 56.27)),
    (-2.157, 0.488, None),  # 10
    (-3.233, 0.41, (1.5346, 56.27)),
    (2.1, 0.21, None),
    (INF, 0.1, (1.5168, 64.19)),
    (INF, 0.455, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (0.316839, 0.0, -1.85038e-02, 0.0, 2.04586e-02, 0.0, -9.99404e-02, 0.0, 1.27716e-01, 0.0, -8.54374e-02),
    4: (0.0, 0.0, -2.94365e-02, 0.0, -3.43413e-02, 0.0, -7.82575e-02, 0.0, 8.7171e-02, 0.0, -4.59363e-02),
    5: (13.014, 1.67935e-02, -8.35766e-02, -1.23588e-01, 7.23961e-01, -1.52473e+00, 1.35182e+00, -5.16077e-01, 7.92295e-02, 0.0, 0.0),
    6: (0.0, 6.50591e-03, -1.16122e-02, -1.74826e-02, 2.47644e-02, 7.07488e-02, 1.53671e-02, -2.26736e-01, 1.75149e-01, 0.0, 0.0),
    7: (23.746, 3.62455e-04, -1.14859e-01, -7.01387e-02, 1.59182e-01, 1.05441e-01, -3.14e-01, 2.19676e-01, -6.05032e-02, 0.0, 0.0),
    8: (0.0, -7.17771e-03, -2.42079e-01, 1.17782e-01, -2.93887e-02, -5.98547e-03, 3.20272e-02, 8.45865e-03, -1.31169e-02, 0.0, 0.0),
    9: (0.0, -3.34741e-02, -5.18223e-02, 5.40343e-02, -5.95705e-02, 1.48315e-03, 1.21028e-02, 1.0921e-02, -5.0083e-03, -3.33923e-03, 1.34052e-03),
    10: (0.0, -4.01035e-02, 1.42989e-01, 1.74519e-02, -2.69365e-02, -4.21555e-03, 5.83557e-04, 1.11056e-03, 5.22803e-04, -3.64735e-05, -1.04531e-04),
    11: (-0.689277, -1.90884e-01, 8.46493e-02, 9.44565e-03, 5.75352e-03, -5.06084e-04, -6.45521e-04, -2.63195e-04, -1.00318e-04, 0.0, 0.0),
    12: (-72.6036, 1.8324e-01, -3.4344e-01, 2.21386e-01, -5.19348e-02, -5.53828e-03, 2.95838e-03, 3.03893e-04, -1.41665e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285568B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
