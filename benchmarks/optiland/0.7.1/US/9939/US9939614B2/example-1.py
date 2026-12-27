"""US9939614B2/example-1: miniature camera lens, 6 elements, 4.89 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 4.89 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.574, 0.912, (1.5346, 56.1)),  # 1
    (10.826, 0.295, None),  # 2: stop
    (-4.771, 0.473, (1.5346, 56.1)),
    (-1.685, 0.048, None),
    (-1.795, 0.816, (1.6355, 23.9)),  # 5
    (-5.058, 0.331, None),
    (-3.211, 0.357, (1.5346, 56.1)),
    (-4.669, 0.054, None),
    (-12.945, 0.256, (1.5346, 56.1)),
    (2.882, 0.066, None),  # 10
    (3.249, 1.4, (1.6142, 26)),
    (3.662, 0.2, None),
    (INF, 0.238, (1.5168, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 9.198e-03, -6.154e-03, -3.882e-03, 2.628e-02, -2.072e-02, 3.65e-03, 2.137e-04),
    2: (0.0, 1.547e-02, -1.957e-02, 1.607e-02, -3.709e-02, 6.649e-03, 3.695e-03, 1.587e-02),
    3: (0.0, -5.861e-02, 1.589e-01, -5.613e-01, 5.298e-01, -5.491e-02, -8.742e-02, -6.561e-02),
    4: (0.0, -7.337e-04, -9.644e-02, 9.046e-02, -6.969e-02, 4.672e-02, -1.785e-03, -5.654e-02),
    5: (0.0, -1.408e-02, -6.729e-02, 1.273e-01, -1.282e-01, -1.172e-02, 1.591e-01, -1.749e-01),
    6: (0.0, 2.366e-03, 2.186e-02, -3.262e-03, 2.157e-02, -7.062e-03, -6.923e-03, 3.009e-03),
    7: (0.0, -1.925e-02, -7.628e-03, 1.018e-02, 7.098e-03, -2.338e-03, -5.498e-04, 7.686e-05),
    8: (0.0, -4.767e-02, 6.429e-03, -2.408e-03, 1.42e-03, 8.694e-04, 1.406e-04, -1.457e-04),
    9: (0.0, -5.522e-02, -1.534e-02, 2.429e-03, 3.614e-03, -1.818e-04, -1.73e-04, 1.29e-05),
    10: (0.0, -8.64e-02, 5.682e-03, 2.436e-03, 4.996e-05, -5.492e-05, -2.328e-05, -2.479e-06),
    11: (0.0, -9.98e-02, 1.842e-02, 5.236e-04, -2.064e-04, -3.175e-05, -9.304e-06, -1.065e-06),
    12: (0.0, -4.166e-02, 2.987e-03, -4.374e-05, 1.386e-05, -1.728e-06, -4.773e-07, 3.362e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9939614B2/example-1")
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
