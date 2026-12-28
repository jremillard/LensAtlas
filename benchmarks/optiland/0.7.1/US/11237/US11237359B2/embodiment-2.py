"""US11237359B2/embodiment-2: miniature camera lens, 6 elements, 3.266 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.266 / 2
HALF_FIELD = 44.775

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.04, 0.22, (1.5445, 55.99)),
    (2.301, 0.035, None),
    (2.311, 0.43, (1.5445, 55.99)),
    (11.29, 0.177, None),  # 5
    (3.379, 0.23, (1.6613, 20.37)),
    (3.352, 0.324, None),
    (-4.487, 0.421, (1.5352, 56.09)),
    (-1.981, 0.207, None),
    (-0.761, 0.291, (1.6713, 19.24)),  # 10
    (-1.205, 0.039, None),
    (1.036, 0.878, (1.5352, 56.09)),
    (1.104, 0.94, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.096313, -7.5506e-02, 4.828e-02, -1.5429e-01, 1.8807e-02, 6.8834e-02, 3.3065e-02, -4.6976e-02),
    3: (1.5236, -9.5019e-03, 2.7525e-02, -2.9847e-01, -1.2601e-01, 2.9832e-01, 3.0273e-01, -4.1304e-01),
    4: (1.4853, 5.9801e-02, 1.8419e-02, -2.1023e-01, -1.0359e-01, 1.3449e-01, 1.956e-01, -3.3017e-01),
    5: (0.0, -1.0655e-01, 7.2237e-02, -1.849e-01, 1.9876e-02, 7.879e-02, -1.0984e-01, 2.7625e-02),
    6: (-5.975, -1.1607e-01, -5.2354e-02, -9.9941e-02, 2.0583e-02, 1.0391e-01, 9.0227e-02, -6.6133e-02),
    7: (3.4376, -4.7204e-02, -8.8659e-02, -5.6072e-03, 5.8092e-02, 8.3212e-03, -1.3599e-02, 1.6849e-03),
    8: (0.0, -1.2552e-01, 3.1722e-02, 1.9685e-02, -2.4252e-02, -5.7635e-03, 8.4208e-02, -6.4987e-02),
    9: (1.4355, -1.2972e-01, 4.8162e-02, 2.4265e-02, 8.0962e-03, 9.8529e-03, 5.1321e-03, -1.2765e-04),
    10: (-5.826, -2.677e-02, -4.7505e-03, 5.479e-03, 2.2997e-04, -3.8999e-03, -1.7272e-03, -6.2435e-05),
    11: (-5.2222, 3.8969e-02, -1.8145e-02, -1.0548e-03, 4.0674e-04, 2.1226e-04, 6.0758e-05, -2.9685e-05),
    12: (-7.1662, -7.3755e-02, 1.1138e-02, 1.1854e-04, -4.7395e-05, -5.3391e-06, -2.0458e-06, 3.34e-07),
    13: (-4.4917, -3.8871e-02, 6.7461e-03, -9.4733e-04, 5.3748e-05, -4.6307e-07, -7.2619e-08, 7.057e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237359B2/embodiment-2")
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
