"""US9063318B2/example-5: miniature camera lens, 7 elements, 4.52 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.52 / 1.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.932, 0.416, (1.5346, 56.16)),  # 1
    (2.205, 0.356, None),
    (INF, -0.31, None),  # 3: stop
    (2.83, 0.825, (1.5438, 55.57)),
    (-4.537, 0.025, None),  # 5
    (2.674, 0.281, (1.6355, 23.911)),
    (1.225, 0.227, None),
    (10.737, 0.391, (1.5438, 55.57)),
    (-6.667, 0.516, None),
    (-2.02, 0.502, (1.6142, 25.577)),  # 10
    (-2.331, 0.027, None),
    (2.411, 0.431, (1.5438, 55.57)),
    (5.386, 0.492, None),
    (-5.074, 0.3, (1.5438, 55.57)),
    (4.201, 0.06, None),  # 15
    (INF, 0.3, (1.5168, 64.198)),
    (INF, 0.661, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.581e-02, -1.347e-02, 3.083e-03, -7.892e-03, 3.742e-03, -5.421e-04, -7.174e-06),
    2: (0.0, -3.076e-02, -1.72e-02, -1.057e-03, 3.389e-04, 2.804e-04, 7.598e-05, -5.35e-05),
    4: (0.0, 1.753e-02, -3.147e-03, 6.771e-03, -3.134e-04, -4.051e-04, 4.239e-05, 3.405e-05),
    5: (0.0, 8.382e-02, -3.551e-02, 3.978e-03, 5.493e-03, -2.306e-03, 2.229e-04, -1.593e-08),
    6: (-23.63, -7.444e-02, 5.772e-03, 7.923e-03, 2.625e-04, -8.276e-04, 2.057e-07, -1.165e-10),
    7: (-5.113, 3.365e-03, -2.559e-02, 2.2e-02, 2.594e-03, -8.566e-03, 4.791e-03, 1.044e-10),
    8: (0.0, 1.333e-01, -2.718e-02, -2.275e-02, 4.214e-03, 7.364e-03, -3.03e-03, 0.0),
    9: (0.0, 1.166e-01, 8.934e-03, -2.356e-02, 6.432e-03, 8.451e-05, -3.635e-04, 0.0),
    10: (0.0, 1.803e-01, -1.183e-01, 4.581e-02, -3.826e-03, -1.811e-03, -3.018e-05, 1.393e-04),
    11: (-1.241, 2.747e-02, -2.152e-02, 4.305e-04, 3.976e-03, -3.477e-04, 1.946e-05, -8.192e-05),
    12: (-11.34, -1.147e-02, -3.964e-02, 7.44e-03, 3.038e-04, -1.288e-04, -3.962e-07, 2.395e-06),
    13: (0.0, 5.069e-03, -4.732e-02, 1.442e-02, -2.197e-03, 1.423e-04, -5.039e-07, 2.55e-06),
    14: (1.286, -6.218e-02, 1.439e-02, -1.796e-04, 5.922e-07, -2.141e-05, 1.447e-06, 4.262e-08),
    15: (-29.74, -5.562e-02, 1.107e-02, -1.025e-03, 4.355e-05, -6.258e-06, -8.289e-07, 2.121e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9063318B2/example-5")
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
