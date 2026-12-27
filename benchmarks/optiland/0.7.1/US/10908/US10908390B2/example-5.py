"""US10908390B2/example-5: miniature camera lens, 6 elements, 3.31 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.31 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.33, None),  # 1: stop
    (2.1406, 0.602, (1.544, 55.57)),
    (23.5863, 0.0155, None),
    (2.04, 0.2, (1.661, 20.37)),
    (1.5565, 0.4607, None),  # 5
    (-500.0, 0.7983, (1.535, 55.66)),
    (-5.9204, 0.1839, None),
    (-1.7552, 0.2, (1.661, 20.37)),
    (-3.311, 0.02, None),
    (1.7315, 0.5954, (1.535, 55.66)),  # 10
    (7.6813, 0.2981, None),
    (1.1024, 0.4697, (1.535, 55.66)),
    (0.8213, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2771, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.6796622, 8.381799e-03, -2.544149e-02, 4.589624e-02, -3.557469e-02, 1.302894e-02, 0.0, 0.0),
    3: (0.0, -1.099758e-01, 3.616598e-01, -5.537791e-01, 4.972717e-01, -2.392764e-01, 4.657713e-02, 0.0),
    4: (-9.274124, -1.478949e-01, 3.27249e-01, -4.874659e-01, 4.203706e-01, -2.025236e-01, 3.331014e-02, 0.0),
    5: (-10.25021, 1.256214e-01, -3.273668e-01, 5.257101e-01, -4.858429e-01, 2.157886e-01, -3.471765e-02, 0.0),
    6: (0.0, -4.102049e-02, -4.453791e-02, 5.828174e-02, -6.201838e-02, 2.798847e-02, -8.906783e-04, 0.0),
    7: (16.9, -1.221947e-01, 7.80565e-02, -9.097921e-02, -7.294586e-02, 2.010423e-01, -1.257541e-01, 2.564746e-02),
    8: (0.0, 2.443058e-02, 2.82891e-01, -6.150904e-01, 5.80635e-01, -2.48242e-01, 3.958836e-02, -4.227878e-04),
    9: (-0.2221992, -1.197585e-01, 2.564806e-01, -3.131831e-01, 2.275702e-01, -8.32796e-02, 1.1171424e-02, 4.023797e-05),
    10: (-2.404203, -6.687427e-02, 8.017958e-02, -8.725373e-02, 4.46379e-02, -1.358618e-02, 2.046545e-03, -9.495191e-05),
    11: (14.00162, 4.082776e-02, -1.370791e-02, -2.100245e-02, 9.384027e-03, -1.748148e-03, 8.202074e-05, 6.984873e-06),
    12: (-1.973073, -4.141993e-01, 2.103464e-01, -8.188859e-02, 2.816204e-02, -7.313164e-03, 1.12584e-03, -7.291178e-05),
    13: (-2.328997, -2.609294e-01, 1.718168e-01, -7.881612e-02, 2.320075e-02, -4.006187e-03, 3.644964e-04, -1.344956e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10908390B2/example-5")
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
