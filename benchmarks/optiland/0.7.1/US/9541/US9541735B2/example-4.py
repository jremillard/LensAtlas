"""US9541735B2/example-4: miniature camera lens, 4 elements, 0.666 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.666 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.003, 1.417, (1.5438, 55.57)),  # 1
    (5.747, 2.308, None),
    (10.135, 0.996, (1.5438, 55.57)),
    (0.988, 2.545, None),
    (2.209, 1.475, (1.6142, 25.58)),  # 5
    (6.632, 0.443, None),
    (INF, 0.086, None),  # 7: stop
    (20.845, 0.91, (1.5346, 56.16)),
    (-0.824, 1.56, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3086, -1.283e-03, 5.38e-06, -6.12e-07, 7.734e-08, -3.619e-09, 0.0),
    3: (2.864, 3.359e-03, -4.212e-04, 1.45e-05, -1.485e-07, -2.638e-09, 4.354e-14),
    4: (-1.02, 6.895e-02, -4.266e-03, 8.205e-03, 7.095e-04, 6.159e-05, -4.335e-08),
    5: (1.399, 1.583e-02, 2.227e-03, 2.037e-03, 2.696e-03, -5.58e-04, 4.944e-08),
    6: (48.08, 1.307e-01, 1.503e-01, 4.193e-01, -2.076e+00, 2.312e+00, -6.316e-02),
    8: (0.0, -1.894e-01, -7.988e-01, -4.945e+00, -3.142e+00, 1.721e+02, -5.738e+00),
    9: (-0.829, -3.338e-02, -3.931e-02, -1.041e-01, -2.165e-01, -3.7e-01, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541735B2/example-4")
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
