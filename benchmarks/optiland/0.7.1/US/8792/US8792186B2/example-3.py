"""US8792186B2/example-3: miniature camera lens, 3 elements, 1.7 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.7 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.194, 0.307, (1.5351, 56.1)),  # 1: stop
    (-102.226, 0.515, None),
    (-0.983, 0.258, (1.5351, 56.1)),
    (-0.899, 0.026, None),
    (0.636, 0.334, (1.5351, 56.1)),  # 5
    (0.522, 0.27, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.175, 7.502e-03, 1.327e+00, -2.634e+01, 8.009e+01, 3.973e+01, 7.143e+02, 0.0),
    2: (-3911000.0, 8.092e-02, -4.4e+00, 1.353e+01, -2.213e+01, -1.271e+01, -2.549e+01, 0.0),
    3: (-20.52, -1.06e-01, 6.837e+00, -9.128e+01, 4.858e+02, -1.486e+03, 2.741e+03, -2.32e+03),
    4: (0.7532, 1.177e+00, -2.841e+00, 6.766e-01, 1.016e+01, 6.084e+00, 1.07e+01, -2.042e+01),
    5: (-2.887, -9.25e-01, -6.394e-01, 5.661e-01, 2.338e+00, -2.299e-01, -1.546e+00, -1.727e+00),
    6: (-2.155, -1.029e+00, 1.033e+00, -5.304e-01, -4.247e-02, -1.399e-01, 5.031e-01, -2.824e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8792186B2/example-3")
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
