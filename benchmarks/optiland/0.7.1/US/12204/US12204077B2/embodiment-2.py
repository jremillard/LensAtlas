"""US12204077B2/embodiment-2: miniature camera lens, 7 elements, 4.732 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.732 / 1.64
HALF_FIELD = 39.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.557, None),  # 1: stop
    (1.989, 0.804, (1.545, 55.81)),
    (10.802, 0.102, None),
    (5.952, 0.24, (1.67, 19.39)),
    (3.307, 0.435, None),  # 5
    (124.742, 0.24, (1.67, 19.39)),
    (-173.776, 0.055, None),
    (-30.111, 0.564, (1.545, 55.81)),
    (-47.895, 0.186, None),
    (5.43, 0.4, (1.5661, 37.71)),  # 10
    (4.682, 0.312, None),
    (3.21, 0.582, (1.545, 55.81)),
    (-7.725, 0.576, None),
    (-3.802, 0.39, (1.5346, 55.69)),
    (3.126, 0.204, None),  # 15
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.468, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -3.8839e-05, 7.2712e-03, -1.725e-02, 2.195e-02, -1.526e-02, 5.4866e-03, -8.4448e-04, 0.0, 0.0),
    3: (0.0, -4.3981e-02, 7.2792e-02, -9.514e-02, 9.8254e-02, -7.227e-02, 3.3326e-02, -8.4873e-03, 8.9322e-04, 0.0),
    4: (0.0, -8.0236e-02, 1.1376e-01, -1.1545e-01, 1.1495e-01, -9.6594e-02, 5.577e-02, -1.7966e-02, 2.4274e-03, 0.0),
    5: (0.0, -4.9367e-02, 7.5512e-02, -6.4667e-02, 5.4763e-02, -3.567e-02, 1.2639e-02, 5.1152e-04, -9.0637e-04, 0.0),
    6: (0.0, -1.5753e-02, -2.2395e-01, 6.1452e-01, -1.047e+00, 1.115e+00, -7.278e-01, 2.6803e-01, -4.2548e-02, 0.0),
    7: (0.0, 1.3342e-01, -6.6946e-01, 1.5704e+00, -2.4639e+00, 2.6004e+00, -1.8042e+00, 7.8242e-01, -1.8972e-01, 1.9412e-02),
    8: (0.0, 1.805e-01, -5.9214e-01, 1.1468e+00, -1.4975e+00, 1.2811e+00, -6.8635e-01, 2.0643e-01, -2.6219e-02, 0.0),
    9: (0.0, -2.3821e-02, -1.5726e-02, -9.7449e-03, 1.3063e-02, -7.4312e-03, 1.4703e-03, 0.0, 0.0, 0.0),
    10: (0.0, -1.3616e-01, 1.2804e-01, -1.6727e-01, 1.4924e-01, -9.8714e-02, 4.3311e-02, -1.0287e-02, 9.7702e-04, 0.0),
    11: (0.0, -1.8443e-01, 1.3516e-01, -1.3431e-01, 1.1793e-01, -8.2936e-02, 4.0172e-02, -1.1568e-02, 1.7556e-03, -1.0803e-04),
    12: (0.13455, -5.4542e-02, 1.3478e-02, -3.9874e-02, 5.3316e-02, -4.2704e-02, 1.9661e-02, -5.2352e-03, 7.5543e-04, -4.5507e-05),
    13: (0.0, 7.8598e-02, -7.7884e-02, 5.0472e-02, -2.339e-02, 6.4714e-03, -9.727e-04, 6.7726e-05, -7.2059e-07, -9.5777e-08),
    14: (0.0, -7.2193e-02, -2.32e-02, 3.2436e-02, -1.0989e-02, 1.9359e-03, -2.0011e-04, 1.2184e-05, -4.0221e-07, 5.4976e-09),
    15: (-0.38058, -1.0381e-01, 2.3547e-02, -1.4018e-03, -1.2024e-03, 4.7328e-04, -8.6056e-05, 8.5986e-06, -4.512e-07, 9.7001e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12204077B2/embodiment-2")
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
