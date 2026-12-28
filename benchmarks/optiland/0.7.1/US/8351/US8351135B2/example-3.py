"""US8351135B2/example-3: wide-angle lens, 4 elements, 2.551 mm, f/2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
OBJECT_DISTANCE = 170.1
STOP = 3
EPD = 2.551 / 2.72

ROWS = [  # radius, thickness, (index at the e line, Abbe number)
    (-3.076, 1.297, (1.8081, 46.6)),  # 1
    (-3.108, 1.279, None),
    (INF, 0.6, None),  # 3: stop
    (3.529, 1.595, (1.5362, 56)),
    (-0.706, 0.105, None),  # 5
    (-0.524, 0.56, (1.855, 23.8)),
    (-1.07, 0.081, None),
    (1.357, 0.702, (1.5362, 56)),
    (1.098, 0.896, None),
    (INF, 0.3, (1.5182, 64.1)),  # 10
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-0.5976389, 6.515514e-03, 1.940366e-02, -3.750844e-03, -2.049205e-03, 6.342451e-04, 1.961016e-04, -9.791369e-05, 1.062992e-05, -5.459797e-08, -1.189039e-08, 3.3261e-10, 3.501438e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-2.150732, 4.487906e-03, 1.546417e-02, -4.112519e-03, -3.532227e-03, 1.867663e-03, -1.137111e-04, -9.387633e-05, 1.869564e-05, -1.878029e-07, -2.190991e-07, -6.935085e-08, 2.875859e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (6.333006, 3.576652e-02, -1.952367e-01, 2.862393e-01, -9.141328e-02, -3.753221e-01, 1.382558e-01, 7.175269e-01, -7.016249e-01, -4.993116e-02, 1.65413e-01, 8.674815e-02, -6.808787e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.157875, -5.500253e-02, -8.022932e-02, 1.53598e-04, 2.489363e-02, 8.501281e-03, -6.799298e-03, -3.519663e-02, 4.387174e-02, -2.228239e-03, -9.531295e-03, -7.889636e-03, 5.857978e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.552472, -2.2516e-02, -3.868244e-01, 1.18877e+00, -1.912875e+00, 2.01405e+00, -1.262641e+00, 4.092488e-01, -5.178931e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.905066, 7.372289e-02, -5.667327e-01, 1.593437e+00, -2.881075e+00, 3.357531e+00, -2.279496e+00, 8.226709e-01, -1.222019e-01, -1.356333e-05, -5.782159e-05, -1.378932e-04, 2.638972e-05, -7.420946e-05, -4.152517e-05, 1.209091e-05, 1.974608e-05, 1.417138e-05, -7.593927e-06),
    8: (-5.216663, 7.745489e-02, -2.169783e-01, 4.144734e-01, -7.842109e-01, 8.6088e-01, -5.128579e-01, 1.582304e-01, -1.99275e-02, -1.227937e-04, 1.042292e-05, 3.001079e-05, -2.094183e-06, 3.376326e-06, 5.800035e-07, -9.780357e-08, -5.43722e-06, 3.639254e-06, -6.307744e-07),
    9: (-2.696644, 2.063397e-02, -1.137505e-01, 6.477051e-02, -2.824968e-02, 1.229271e-02, 2.207477e-03, -3.144311e-03, 3.406526e-04, -5.129692e-04, 3.264965e-04, -4.249934e-05, 6.885887e-05, -2.970756e-05, -8.761259e-06, 7.072636e-06, -2.733851e-06, 9.148677e-07, -1.279907e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8351135B2/example-3")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
