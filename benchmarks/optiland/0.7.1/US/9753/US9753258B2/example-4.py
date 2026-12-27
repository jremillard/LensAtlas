"""US9753258B2/example-4: miniature camera lens, 6 elements, 7.17 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.17 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.719, None),  # 1: stop
    (3.101, 1.008, (1.544, 55.57)),
    (-105.032, 0.03, None),
    (3.948, 0.3, (1.635, 23.97)),
    (2.4, 1.035, None),  # 5
    (20.838, 1.018, (1.535, 55.66)),
    (17.123, 0.107, None),
    (INF, 0.749, (1.535, 55.66)),
    (INF, 0.211, None),
    (-68.431, 0.708, (1.544, 55.57)),  # 10
    (-3.096, 0.094, None),
    (-16.277, 1.059, (1.614, 25.58)),
    (99.0, 0.798, None),
    (60.929, 0.677, (1.535, 55.66)),
    (3.116, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.73, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.729e-03, -3.816e-04, 1.019e-04, 4.292e-06, 0.0, 0.0, 0.0),
    3: (0.0, 2.789e-03, 7.342e-04, -1.432e-04, 1.091e-06, 0.0, 0.0, 0.0),
    4: (0.0, -3.857e-02, 1.293e-02, -2.327e-03, 1.515e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.53e-02, 1.409e-02, -2.391e-03, 6.743e-05, 3.066e-05, 0.0, 0.0),
    6: (0.0, -5.722e-03, -1.1e-03, 2.436e-04, -6.109e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.327e-02, -6.278e-04, -7.069e-05, 3.817e-06, 0.0, 0.0, 0.0),
    8: (0.0, -1.643e-02, 3.976e-04, 1.616e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.791e-02, -4.885e-04, 1.51e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.725e-02, 3.09e-03, -7.746e-04, 5.45e-05, 0.0, 0.0, 0.0),
    11: (-1.417, 3.325e-03, 2.141e-03, -5.581e-04, 4.065e-05, 0.0, 0.0, 0.0),
    12: (0.0, 6.284e-03, -2.754e-04, -1.031e-03, 3.059e-04, -4.099e-05, 2.021e-06, 0.0),
    13: (0.0, 6.519e-03, -4.211e-03, 8.857e-04, -1.144e-04, 8.841e-06, -3.832e-07, 7.355e-09),
    14: (0.0, -2.745e-02, 1.074e-03, 3.881e-04, -5.227e-05, 2.675e-06, -5.813e-08, 3.794e-10),
    15: (-5.216, -2.075e-02, 2.598e-03, -2.322e-04, 1.39e-05, -4.632e-07, 6.269e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753258B2/example-4")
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
