"""US8199416B2/example-6: wide-angle lens, 4 elements, 2.641 mm, f/2.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 2.641 / 2.93

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (-2.439, 0.84, (1.8881, 40.8)),  # 1
    (-2.526, 1.087, None),
    (INF, 0.035, None),  # 3: stop
    (4.431, 1.713, (1.5661, 60.7)),
    (-1.34, 0.32, None),  # 5
    (-0.52, 0.388, (1.855, 23.8)),
    (-1.022, 0.091, None),
    (1.629, 1.068, (1.6998, 55.5)),
    (5.027, 0.471, None),
    (INF, 0.98, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0900547, 9.204584e-03, 2.382473e-02, -6.575811e-03, -2.72561e-03, 7.565657e-04, 3.475226e-04, -1.092987e-04, 4.986111e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-2.216693, 6.857257e-03, 1.708855e-02, -7.028084e-03, -3.988928e-03, 2.564667e-03, -1.158955e-04, -1.573769e-04, 2.723828e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-3.119, 1.332818e-02, -9.123372e-02, 2.453142e-01, -1.540389e-01, -4.006448e-01, 2.053007e-01, 9.673737e-01, -9.092781e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.782157, -2.527286e-02, -3.824106e-02, 5.771852e-02, 3.191076e-02, -2.304744e-02, -4.485357e-02, -5.812226e-02, 5.423379e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.9651467, 4.508318e-02, -2.704025e-01, 1.197024e+00, -1.936086e+00, 1.997459e+00, -1.286122e+00, 3.906907e-01, -2.557777e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.682487, -1.231462e-02, -4.714562e-01, 1.610126e+00, -2.896644e+00, 3.352613e+00, -2.275976e+00, 8.272771e-01, -1.247229e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.545459, -9.126932e-02, -2.055512e-01, 4.388019e-01, -7.898259e-01, 8.57208e-01, -5.127449e-01, 1.58416e-01, -1.971064e-02, -7.124516e-05, -2.501249e-05, 3.014397e-05, -2.79009e-06, 5.782853e-06, -3.112704e-06, -1.799342e-06, -8.69045e-06, 8.1e-06, -1.751946e-06),
    9: (1.896911, -1.403305e-02, 5.560846e-02, -8.022034e-02, 1.425856e-03, 2.128992e-02, 1.183797e-03, -4.13895e-03, 1.490146e-04, -4.970768e-04, 3.408595e-04, -2.181979e-05, 6.583701e-05, -2.952807e-05, -9.590923e-06, 7.147481e-06, -2.596891e-06, 8.958794e-07, -1.339527e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8199416B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterialE(*glass) if glass else "air",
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
