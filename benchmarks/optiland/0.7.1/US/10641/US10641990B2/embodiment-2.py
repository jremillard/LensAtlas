"""US10641990B2/embodiment-2: miniature camera lens, 6 elements, 3.805 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.1
HALF_FIELD = 38.225

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.346, 0.24, (1.8052, 25.46)),
    (1.643, 0.047, None),
    (1.575, 0.634, (1.5445, 55.99)),
    (-8.157, 0.613, None),  # 5
    (-36.218, 0.319, (1.651, 21.51)),
    (5.734, 0.307, None),
    (-2.429, 0.473, (1.7738, 47.17)),
    (-1.598, 0.035, None),
    (9.851, 0.599, (1.5352, 56.09)),  # 10
    (-5.257, 0.608, None),
    (-1.81, 0.24, (1.5352, 56.09)),
    (5.006, 0.179, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.8939, -3.0625e-03, -4.156e-02, -3.9797e-02, 5.717e-02, 3.1938e-02, -1.043e-01, 5.4547e-02),
    3: (-5.4731, -7.4128e-03, -3.3258e-02, -6.3666e-02, 9.944e-02, -4.4363e-02, -1.8493e-02, 2.012e-02),
    4: (-3.9235, 6.0134e-02, 1.3752e-02, -3.473e-02, 3.9002e-02, -8.0572e-03, -7.6268e-03, 2.7752e-03),
    5: (0.0, -2.7327e-02, 1.2065e-02, 3.4712e-02, -3.6219e-02, 2.5629e-02, -2.3062e-02, 7.2526e-03),
    6: (0.0, -2.2464e-01, 1.9535e-02, 4.3642e-02, -7.9405e-02, 8.2576e-03, 6.4823e-02, -4.1137e-02),
    7: (0.0, -1.7219e-01, 4.9416e-02, -1.284e-02, 2.3887e-03, 2.5662e-03, -5.722e-04, 1.2246e-03),
    8: (2.0264, 3.5129e-02, -2.3768e-02, 1.4309e-02, 6.4218e-04, -9.4246e-04, 6.1963e-04, 9.246e-04),
    9: (-2.9654, -5.5705e-02, 5.9529e-03, 5.104e-03, -1.3195e-03, -8.2418e-05, 2.9862e-04, 2.8876e-05),
    10: (0.0, -1.8714e-02, 4.7284e-03, -7.1623e-04, -4.0184e-04, 6.0972e-06, 1.7734e-05, -6.5627e-06),
    11: (0.0, 1.4237e-03, 3.0817e-03, 3.8158e-04, -1.7484e-04, -5.1555e-05, -1.5312e-06, 2.1646e-06),
    12: (-4.6872, -4.0032e-02, 4.6643e-03, 7.1269e-04, -4.9719e-05, -4.9759e-06, -1.2394e-06, 3.6929e-07),
    13: (0.044414, -3.3968e-02, 2.8573e-03, -6.4686e-06, -2.4764e-05, -3.3565e-06, 1.0814e-07, 4.8788e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10641990B2/embodiment-2")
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
