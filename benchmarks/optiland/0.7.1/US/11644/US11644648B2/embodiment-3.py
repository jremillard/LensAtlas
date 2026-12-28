"""US11644648B2/embodiment-3: wide-angle lens, 6 elements, 3.09 mm, f/2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.09 / 2.47
HALF_FIELD = 45.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.025, None),  # 1: stop
    (2.433, 0.262, (1.5445, 55.99)),
    (2.856, 0.136, None),
    (-3.119, 0.269, (1.5445, 55.99)),
    (-1.497, 0.03, None),  # 5
    (2.469, 0.303, (1.6613, 20.37)),
    (2.044, 0.363, None),
    (-6.449, 0.535, (1.5352, 56.09)),
    (-1.842, 0.311, None),
    (-0.619, 0.376, (1.6713, 19.24)),  # 10
    (-0.99, 0.03, None),
    (0.898, 0.672, (1.5352, 56.09)),
    (0.986, 1.273, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (4.0609, -1.2318e-01, 2.2034e-02, -6.7653e+00, 6.3775e+01, -2.7297e+02, 5.4445e+02, -4.1574e+02),
    3: (0.67503, -9.9804e-02, 4.6885e-01, -5.9345e+00, 1.3165e+01, 6.4969e+00, -9.4287e+01, 1.178e+02),
    4: (-9.7, 9.0843e-02, -4.7633e-01, -6.0391e-01, 2.9876e+00, -1.1169e+01, 1.009e+00, 2.8241e+01),
    5: (0.5321, -8.4421e-02, 4.6182e-01, -1.3947e+00, 3.1386e-01, 2.1827e+00, 7.916e+00, -1.1716e+01),
    6: (-49.04, -8.1839e-02, -2.4428e-01, 9.3164e-02, 1.7019e-01, 5.7111e-02, -1.5942e-01, -3.3064e-01),
    7: (-15.692, -1.1377e-01, -7.4071e-02, 2.1958e-03, 3.5532e-03, 1.0231e-02, 2.8164e-04, -3.9041e-02),
    8: (-9.8641, -7.1889e-02, 5.8639e-02, 6.5431e-03, -3.1369e-02, -4.2143e-03, 5.6547e-02, -3.2593e-02),
    9: (1.182, -5.7994e-02, 5.0937e-02, 1.1109e-02, 4.5312e-03, 1.0656e-02, 4.0266e-03, -3.9934e-03),
    10: (-3.3699, -1.3367e-02, -8.4438e-03, 1.2634e-02, -1.9973e-03, -5.4468e-03, -1.3789e-03, 1.029e-03),
    11: (-2.8726, 4.6515e-02, -1.2025e-02, -1.1923e-03, 2.7086e-04, 1.3548e-04, 6.8801e-05, 3.575e-05),
    12: (-4.0431, -5.6214e-02, 1.9568e-03, -2.7799e-04, -4.6418e-05, -1.0812e-05, -8.4075e-07, 5.4648e-07),
    13: (-3.7239, -4.4468e-02, 6.5461e-03, -8.933e-04, 3.3385e-05, 2.8718e-06, 1.3194e-07, -6.3037e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644648B2/embodiment-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
