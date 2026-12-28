"""US10203482B2/example-9: miniature camera lens, 6 elements, 3.86 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.86 / 2.2
HALF_FIELD = 38.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.27, None),  # 1: stop
    (1.418, 0.605, (1.5443, 55.86)),
    (6.949, 0.032, None),
    (9.339, 0.223, (1.6391, 23.25)),
    (3.376, 0.307, None),  # 5
    (8.309, 0.36, (1.5348, 55.66)),
    (21.223, 0.335, None),
    (-5.882, 0.32, (1.6391, 23.25)),
    (-14.711, 0.119, None),
    (11.304, 0.523, (1.5348, 55.66)),  # 10
    (-1.329, 0.062, None),
    (-12.951, 0.508, (1.5348, 55.66)),
    (1.06, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.596, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9531, 3.395e-02, 6.286e-02, -2.029e-01, 3.16e-01, -2.175e-01, 0.0, 0.0),
    3: (0.0, -3.642e-01, 8.69e-01, -1.054e+00, 4.108e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.934e-01, 1.136e+00, -1.318e+00, 5.291e-01, 5.611e-02, 0.0, 0.0),
    5: (0.0, -1.082e-01, 5.019e-01, -5.123e-01, 2.587e-01, 6.857e-02, 0.0, 0.0),
    6: (0.0, -1.828e-01, 6.653e-02, -8.182e-02, 7.324e-02, 6.212e-02, 0.0, 0.0),
    7: (0.0, -1.166e-01, -1.224e-01, 2.065e-01, -2.23e-01, 1.464e-01, 0.0, 0.0),
    8: (0.0, -5.136e-02, -5.208e-02, 4.408e-02, -1.32e-01, 1.448e-01, -4.854e-02, 0.0),
    9: (0.0, -1.435e-01, 1.393e-01, -2.507e-01, 2.88e-01, -1.715e-01, 5.253e-02, -6.757e-03),
    10: (0.0, -5.24e-03, -1.902e-02, -2.17e-02, 7.136e-03, 0.0, 0.0, 0.0),
    11: (-9.435, 8.597e-02, -1.548e-02, -1.697e-02, -6.481e-03, 1.079e-02, -3.443e-03, 3.457e-04),
    12: (0.0, -1.465e-01, 3.878e-02, 2.208e-02, -1.329e-02, 2.515e-03, -1.661e-04, -1.454e-07),
    13: (-7.741, -1.203e-01, 6.928e-02, -3.218e-02, 9.897e-03, -1.866e-03, 1.92e-04, -8.138e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-9")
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
