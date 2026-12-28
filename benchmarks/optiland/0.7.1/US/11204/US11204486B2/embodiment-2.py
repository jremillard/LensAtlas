"""US11204486B2/embodiment-2: wide-angle lens, 6 elements, 3.166 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.166 / 2.2
HALF_FIELD = 45.295

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (4.894, 0.22, (1.5445, 55.99)),
    (9.565, 0.035, None),
    (3.692, 0.656, (1.5445, 55.99)),
    (-5.391, 0.265, None),  # 5
    (5.152, 0.214, (1.6713, 19.24)),
    (5.698, 0.306, None),
    (-0.832, 0.22, (1.6713, 19.24)),
    (-1.355, 0.03, None),
    (4.585, 0.728, (1.5352, 56.12)),  # 10
    (-3.288, 0.035, None),
    (1.554, 0.708, (1.5352, 56.12)),
    (1.071, 0.954, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (4.9805, -5.7995e-02, 1.7234e-01, -2.5694e-01, -1.491e-02, 1.6659e-01, 5.6172e-01, -6.4963e-01),
    3: (61.711, 4.3575e-02, 1.7249e-01, -3.373e-01, -2.0702e-01, 3.5499e-01, 1.4809e+00, -3.5214e-01),
    4: (-12.996, 4.8218e-02, 5.246e-02, -3.6257e-01, -2.7926e-01, 3.158e-01, 2.1268e+00, -1.2729e+00),
    5: (0.0, -2.0216e-01, -9.9818e-02, 1.1856e-01, 4.4756e-02, -1.0774e-01, -5.4687e-02, 2.5402e-01),
    6: (-6.9852, -1.7244e-01, -1.9699e-01, 1.3154e-02, 1.0851e-01, 4.0085e-01, 3.545e-01, -6.9144e-01),
    7: (7.9994, -2.4647e-02, -1.1745e-01, 1.0698e-01, 1.9805e-01, -1.149e-01, -3.3437e-01, 2.7935e-01),
    8: (-2.2945, 8.1814e-02, 2.1192e-01, 1.5159e-01, -1.1544e-01, -2.8685e-01, -6.0088e-02, 1.5552e-01),
    9: (-3.1802, -6.7692e-02, 1.5557e-01, 1.126e-02, -2.0218e-02, -1.8701e-02, -2.2946e-02, 1.7603e-02),
    10: (0.0, -3.3676e-02, -6.4458e-03, 1.6265e-03, -5.4859e-03, -1.5299e-03, 1.2547e-03, -2.943e-04),
    11: (0.0, 1.1822e-01, -3.8977e-02, -1.0349e-03, 1.2578e-03, -4.7117e-07, -7.2437e-05, 1.0101e-05),
    12: (-7.8012, -7.7249e-02, 1.2794e-02, 3.9063e-05, -8.9439e-05, -8.2936e-06, 1.1446e-06, 0.0),
    13: (-4.0582, -4.9949e-02, 8.3323e-03, -1.0496e-03, 6.7537e-05, 9.9365e-07, -9.2275e-08, -2.0567e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11204486B2/embodiment-2")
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
