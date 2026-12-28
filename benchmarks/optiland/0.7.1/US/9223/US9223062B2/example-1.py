"""US9223062B2/example-1: miniature camera lens, 4 elements, 2.89 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.89 / 2.24
HALF_FIELD = 37.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.344, 0.527, (1.5346, 56.16)),
    (-3.346, 0.034, None),
    (-4.924, 0.3, (1.6142, 25.58)),
    (3.059, 0.56, None),  # 5
    (-3.821, 0.613, (1.5346, 56.16)),
    (-0.763, 0.036, None),
    (4.343, 0.4, (1.5346, 56.16)),
    (0.662, 0.25, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2548, -2.698e-02, 1.23e-01, -9.851e-01, 2.014e+00, -1.795e+00, 0.0, 0.0),
    3: (0.0, 4.854e-01, -2.371e+00, 6.115e+00, -8.047e+00, 3.937e+00, 0.0, 0.0),
    4: (0.0, 5.673e-01, -2.206e+00, 5.654e+00, -6.81e+00, 3.226e+00, 0.0, 0.0),
    5: (-0.05764, 2.529e-01, -3.346e-01, 3.421e-01, 5.099e-01, -5.118e-01, 0.0, 0.0),
    6: (-6.591, 1.852e-01, -4.928e-01, 1.15e+00, -1.997e+00, 1.814e+00, -6.96e-01, -6.412e-04),
    7: (-4.975, -4.839e-02, 1.048e-03, 6.438e-02, 4.744e-03, -7.52e-02, 5.174e-02, -1.145e-02),
    8: (0.0, -3.259e-01, 1.192e-01, 9.796e-03, -6.506e-03, -3.045e-03, 1.42e-03, -1.477e-04),
    9: (-5.729, -1.906e-01, 1.192e-01, -6.064e-02, 1.92e-02, -3.355e-03, 1.696e-04, 1.817e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-1")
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
