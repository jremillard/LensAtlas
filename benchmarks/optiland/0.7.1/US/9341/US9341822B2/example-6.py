"""US9341822B2/example-6: miniature camera lens, 6 elements, 4.59 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.59 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.394, 0.324, (1.5346, 56.1)),  # 1
    (2.506, 0.078, None),  # 2: stop
    (2.498, 0.778, (1.5346, 56.1)),
    (-4.033, 0.03, None),
    (9.929, 0.25, (1.6355, 24)),  # 5
    (2.749, 0.751, None),
    (-1.844, 0.401, (1.5346, 56.1)),
    (-1.669, 0.232, None),
    (2.58, 0.688, (1.6142, 26)),
    (2.218, 0.581, None),  # 10
    (-2.659, 0.49, (1.5346, 56.1)),
    (-4.576, 0.04, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.646, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.447e-02, 2.499e-03, -7.205e-02, 4.892e-02, -5.711e-04, -1.577e-02, 5.19e-03),
    2: (0.0, -6.909e-02, -9.439e-02, -1.939e-02, 2.926e-02, 5.104e-02, -5.806e-02, 1.51e-02),
    3: (0.0, 2.859e-02, -5.882e-02, 3.748e-03, 1.056e-02, 1.872e-02, -1.482e-02, -1.925e-03),
    4: (0.0, 8.676e-03, -2.236e-03, 5.505e-03, -1.88e-02, 3.832e-03, -7.443e-04, -4.898e-04),
    5: (0.0, -1.455e-01, 2.401e-02, -6.875e-03, 5.477e-04, 1.407e-02, -8.432e-03, 1.879e-03),
    6: (0.0, -1.253e-01, 2.536e-02, 1.986e-03, -3.142e-04, -7.558e-03, 7.643e-03, -1.722e-03),
    7: (0.0, 1.443e-01, -1.142e-01, 8.684e-02, -7.662e-02, 4.838e-02, -2.309e-02, 4.006e-03),
    8: (0.0, 3.238e-02, 2.005e-02, -4.774e-03, 3.102e-03, -5.191e-03, 2.182e-03, 1.113e-04),
    9: (0.0, -1.806e-01, 3.29e-02, 2.012e-03, -8.917e-03, 1.206e-03, 2.038e-04, -2.055e-05),
    10: (0.0, -1.786e-01, 4.41e-02, -1.25e-02, 1.273e-03, 2.399e-04, -7.472e-05, 5.332e-06),
    11: (0.0, -1.867e-02, 1.627e-02, -2.858e-03, 4.966e-04, -7.39e-05, 2.9e-06, 2.802e-07),
    12: (0.0, -1.489e-02, 2.173e-02, -5.825e-03, 5.278e-04, 2.004e-05, -6.555e-06, 3.081e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341822B2/example-6")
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
