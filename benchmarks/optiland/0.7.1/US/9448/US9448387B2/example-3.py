"""US9448387B2/example-3: miniature camera lens, 6 elements, 4.29 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.29 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.463, 0.516, (1.5346, 56.1)),  # 1
    (-5.004, 0.134, None),  # 2: stop
    (-9.355, 0.72, (1.5346, 56.1)),
    (-1.972, 0.039, None),
    (-5.603, 0.279, (1.6355, 24)),  # 5
    (4.021, 0.561, None),
    (-2.442, 0.6, (1.6142, 26)),
    (-1.891, 0.091, None),
    (2.907, 0.734, (1.5346, 56.1)),
    (2.515, 0.457, None),  # 10
    (-16.09, 0.427, (1.5346, 56.1)),
    (3.316, 0.1, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.584, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.535e-02, -1.917e-03, -3.996e-02, 2.333e-02, 1.081e-02, -2.193e-02, 9.435e-03),
    2: (0.0, -2.325e-02, 2.571e-03, -2.87e-02, 1.924e-02, 2.771e-02, -5.11e-02, 2.623e-02),
    3: (0.0, 3.729e-02, -2.472e-02, 2.208e-02, -5.372e-02, 2.066e-02, -5.735e-03, 3.828e-03),
    4: (0.0, -1.774e-02, -2.12e-02, 2.435e-03, 2.765e-04, -1.088e-03, 8.235e-04, -8.619e-04),
    5: (0.0, -1.499e-01, 4.691e-02, 2.405e-02, -6.608e-04, 1.293e-02, -1.463e-02, 3.594e-03),
    6: (0.0, -9.285e-02, 3.888e-02, -1.381e-04, 1.635e-03, -6.993e-03, 6.317e-03, -2.025e-03),
    7: (0.0, 1.345e-01, -1.21e-01, 8.433e-02, -5.928e-02, 9.524e-03, 5.904e-03, -1.696e-03),
    8: (0.0, 3.338e-02, 1.778e-02, -1.402e-02, 1.194e-03, -1.082e-03, 2.965e-04, 2.943e-04),
    9: (0.0, -1.536e-01, 5.27e-02, -2.085e-02, 2.263e-03, -2.503e-04, 1.772e-04, -2.603e-05),
    10: (0.0, -1.236e-01, 2.837e-02, -8.354e-03, 8.999e-04, 2.096e-04, -5.171e-05, 2.609e-06),
    11: (0.0, -8.659e-02, 1.54e-02, 2.172e-04, 2.345e-05, -5.824e-05, 6.479e-06, -1.62e-07),
    12: (0.0, -9.707e-02, 2.519e-02, -3.641e-03, 1.958e-04, 8.746e-06, -1.719e-06, 6.825e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9448387B2/example-3")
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
