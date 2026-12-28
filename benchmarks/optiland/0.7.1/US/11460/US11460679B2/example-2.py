"""US11460679B2/example-2: wide-angle lens, 5 elements, 1.08 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.08 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.3462, 1.6207, (1.773, 49.61)),  # 1
    (2.4061, 2.4913, None),
    (28.0, 0.7, (1.535, 56.11)),
    (1.4819, 0.7262, None),
    (15.0, 1.1366, (1.923, 20.87)),  # 5
    (-5.9976, 0.9787, None),
    (INF, 0.5262, None),  # 7: stop
    (2.2216, 1.542, (1.535, 56.11)),
    (-1.0057, 0.05, None),
    (-0.8951, 0.4, (1.661, 20.37)),  # 10
    (-1.683, 0.2, None),
    (INF, 0.61, (1.517, 64.17)),
    (INF, 1.9215, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -4.37841e-02, 1.628357e-02, -5.139827e-03, 9.986164e-04, -9.486833e-05, 3.155069e-06, 0.0),
    4: (0.0, -8.783401e-02, 6.430488e-02, -1.564028e-01, 2.079809e-01, -1.601155e-01, 6.333459e-02, -1.025275e-02),
    8: (0.0, -8.453853e-03, 1.065343e-02, -3.342274e-02, 1.596764e-02, -2.078143e-03, 0.0, 0.0),
    9: (-0.6, 1.606601e-01, 7.718018e-02, -2.104236e-01, 1.962282e-01, -8.190882e-02, 1.337786e-02, 0.0),
    10: (-0.909139, 1.678151e-01, 4.734845e-02, -1.23024e-01, 1.229087e-01, -5.413078e-02, 8.37792e-03, 0.0),
    11: (-0.6262823, 8.206727e-02, -8.19862e-03, 4.982409e-02, -5.150573e-02, 3.906853e-02, -1.612314e-02, 2.368828e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460679B2/example-2")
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
