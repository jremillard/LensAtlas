"""US11668900B2/embodiment-1: wide-angle lens, 5 elements, 1.948 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.948 / 2.45
HALF_FIELD = 52.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.009, None),  # 1: stop
    (2.285, 0.312, (1.5444, 55.82)),
    (239.484, 0.062, None),
    (-2.905, 0.234, (1.5444, 55.82)),
    (-1.919, 0.027, None),  # 5
    (1.81, 0.231, (1.67, 19.39)),
    (1.78, 0.263, None),
    (-1.008, 0.675, (1.5346, 55.69)),
    (-0.445, 0.04, None),
    (3.346, 0.422, (1.67, 19.39)),  # 10
    (0.625, 0.478, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-8.6958, -1.4472e-01, 2.7046e+00, -2.645e+02, 8.23e+03, -1.4048e+05, 1.3934e+06, -7.9943e+06, 2.4591e+07, -3.1375e+07),
    3: (-96.445, -1.2255e+00, 3.1872e+01, -8.9605e+02, 1.3257e+04, -1.1731e+05, 6.3236e+05, -2.0235e+06, 3.512e+06, -2.5289e+06),
    4: (-99.003, -8.125e-01, 2.8068e+01, -7.2729e+02, 1.0541e+04, -9.1729e+04, 4.8649e+05, -1.5345e+06, 2.6385e+06, -1.8994e+06),
    5: (-9.8123, -1.9175e+00, 3.3271e+01, -3.4941e+02, 2.4987e+03, -1.196e+04, 3.8283e+04, -7.9272e+04, 9.5629e+04, -5.0591e+04),
    6: (-43.625, -1.8457e+00, 2.8226e+01, -3.1774e+02, 2.2374e+03, -1.0372e+04, 3.159e+04, -6.0451e+04, 6.5461e+04, -3.0437e+04),
    7: (-0.074883, -7.6556e-01, 3.0951e+00, -1.1459e+01, 6.3669e+00, 1.038e+02, -3.9591e+02, 6.6635e+02, -5.6055e+02, 1.9124e+02),
    8: (-0.11051, 7.8394e-02, -7.7318e-01, 1.7435e+01, -8.6905e+01, 2.4092e+02, -4.0938e+02, 4.2511e+02, -2.4912e+02, 6.309e+01),
    9: (-2.9286, -7.8331e-01, 1.43e+00, -3.5137e+00, 8.8705e+00, -2.5036e+01, 6.0425e+01, -9.1192e+01, 7.34e+01, -2.3768e+01),
    10: (-50.999, 2.5753e-01, -9.9923e-01, 1.6503e+00, -1.9495e+00, 1.7171e+00, -1.0679e+00, 4.2072e-01, -9.0818e-02, 8.0163e-03),
    11: (-7.3585, 1.2879e-02, -2.1147e-01, 2.5989e-01, -1.8237e-01, 8.612e-02, -2.9303e-02, 6.981e-03, -1.0253e-03, 6.8226e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11668900B2/embodiment-1")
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
