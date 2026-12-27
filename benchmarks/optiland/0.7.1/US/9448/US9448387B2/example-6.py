"""US9448387B2/example-6: miniature camera lens, 6 elements, 4.42 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.42 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.438, 0.525, (1.5346, 56.1)),  # 1
    (-5.0, 0.105, None),  # 2: stop
    (-6.491, 0.716, (1.5346, 56.1)),
    (-2.18, 0.071, None),
    (-10.432, 0.279, (1.6355, 24)),  # 5
    (3.495, 0.518, None),
    (-2.26, 0.6, (1.6142, 26)),
    (-2.082, 0.091, None),
    (3.027, 1.182, (1.5346, 56.1)),
    (2.475, 0.323, None),  # 10
    (9.088, 0.358, (1.5346, 56.1)),
    (3.835, 0.1, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.731, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.124e-02, -6.397e-03, -4.038e-02, 2.15e-02, 8.504e-03, -1.982e-02, 8.8e-03),
    2: (0.0, -2.862e-02, 1.387e-03, -2.868e-02, 8.664e-03, 4.09e-02, -5.307e-02, 2.202e-02),
    3: (0.0, 3.252e-02, -1.802e-02, 2.463e-02, -5.006e-02, 3.297e-02, -1.385e-02, 4.26e-03),
    4: (0.0, -1.717e-02, -1.864e-02, 3.377e-04, 4.36e-04, -4.128e-04, 1.749e-03, -9.217e-04),
    5: (0.0, -1.669e-01, 3.449e-02, 1.711e-02, 1.272e-03, 1.558e-02, -1.45e-02, 3.06e-03),
    6: (0.0, -1.013e-01, 3.107e-02, -2.091e-03, 2.399e-03, -7.179e-03, 6.162e-03, -1.932e-03),
    7: (0.0, 1.764e-01, -1.312e-01, 9.052e-02, -5.515e-02, 6.803e-03, 6.051e-03, -1.996e-03),
    8: (0.0, 1.544e-02, 2.808e-02, -1.245e-02, 5.63e-04, -1.402e-03, 3.276e-04, 2.191e-04),
    9: (0.0, -1.589e-01, 6.782e-02, -2.826e-02, 5.799e-03, -1.55e-03, 3.395e-04, 2.769e-06),
    10: (0.0, -1.297e-01, 2.914e-02, -8.582e-03, 9.292e-04, 1.999e-04, -5.198e-05, 2.927e-06),
    11: (0.0, -1.069e-01, 1.578e-02, 4.037e-04, 1.271e-05, -5.888e-05, 6.394e-06, -1.28e-07),
    12: (0.0, -8.19e-02, 2.405e-02, -3.662e-03, 2.028e-04, 9.91e-06, -1.747e-06, 6.099e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9448387B2/example-6")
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
