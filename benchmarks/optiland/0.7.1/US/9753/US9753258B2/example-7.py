"""US9753258B2/example-7: miniature camera lens, 6 elements, 7.04 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.04 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.563, None),  # 1: stop
    (3.185, 0.955, (1.544, 55.57)),
    (21.247, 0.161, None),
    (4.17, 0.269, (1.639, 23.25)),
    (3.092, 0.479, None),  # 5
    (35.925, 0.904, (1.535, 55.66)),
    (-5.595, 0.23, None),
    (-3.159, 1.123, (1.614, 25.58)),
    (-6.352, 0.066, None),
    (INF, 0.5, (1.535, 55.66)),  # 10
    (INF, 0.314, None),
    (3.815, 0.92, (1.544, 55.57)),
    (8.008, 0.954, None),
    (-24.533, 0.917, (1.535, 55.66)),
    (3.921, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.637, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.036e-03, -3.033e-03, 3.428e-03, -1.775e-03, 5.42e-04, -8.54e-05, 5.834e-06),
    3: (-9.541, -5.014e-03, -1.288e-03, 8.005e-03, -6.544e-03, 2.647e-03, -5.469e-04, 4.528e-05),
    4: (-8.827, -3.517e-02, 2.86e-03, 1.043e-02, -1.004e-02, 4.501e-03, -1.043e-03, 9.707e-05),
    5: (-6.537, -2.61e-02, 4.174e-03, -5.571e-04, -1.499e-04, 8.451e-05, -2.129e-05, 2.963e-06),
    6: (0.0, -1.476e-02, 3.283e-03, -7.073e-03, 4.614e-03, -1.821e-03, 4.294e-04, -4.494e-05),
    7: (4.743, -8.479e-03, -1.782e-03, -1.588e-03, 1.072e-03, -3.03e-04, 4.267e-05, -2.475e-06),
    8: (-4.879, -2.167e-02, 1.257e-03, -1.425e-03, 8.097e-04, -2.776e-04, 4.764e-05, -2.466e-06),
    9: (0.0, -4.712e-03, 4.8e-04, -3.037e-05, 2.057e-06, 3.13e-06, 4.711e-07, 0.0),
    10: (0.0, -4.1587e-04, -9.942e-05, -1.53e-05, -3.813e-06, 8.76e-07, 4.518e-07, -5.702e-08),
    11: (0.0, -1.304e-02, 1.818e-03, 2.816e-04, -1.019e-04, 8.705e-06, 1.472e-07, -4.186e-08),
    12: (-7.888, 6.314e-03, -1.007e-02, 2.746e-03, -4.385e-04, 3.628e-05, -1.265e-06, 8.138e-09),
    13: (0.0, 1.824e-02, -1.258e-02, 3.014e-03, -4.332e-04, 3.706e-05, -1.704e-06, 3.209e-08),
    14: (0.0, -2.214e-02, 1.134e-03, 2.653e-04, -3.732e-05, 1.907e-06, -3.835e-08, 0.0),
    15: (-0.4352, -3.253e-02, 4.438e-03, -5.084e-04, 4.074e-05, -2.029e-06, 5.469e-08, -6.089e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753258B2/example-7")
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
