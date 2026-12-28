"""US9134506B2/example-1: miniature camera lens, 5 elements, 3.27 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.27 / 2.6
HALF_FIELD = 42.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.238, 0.44, (1.544, 55.6)),
    (-7.636, 0.03, None),
    (-6.63, 0.25, (1.638, 23.3)),
    (3.665, 0.21, None),  # 5
    (6.102, 0.333, (1.535, 56.1)),
    (5.346, 0.267, None),
    (-1.607, 0.347, (1.544, 55.6)),
    (-0.772, 0.421, None),
    (-3.843, 0.25, (1.525, 56)),  # 10
    (1.246, 0.2, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.18, 1.485e-03, -1.757e-01, -2.386e-01, -3.473e-01, 0.0, 0.0, 0.0),
    3: (0.0, -4.595e-02, -4.501e-02, -5.98e-02, -1.528e+00, 2.039e+00, 0.0, 0.0),
    4: (0.0, 2.775e-01, 4.381e-01, -2.765e-01, -1.364e+00, 2.539e+00, 0.0, 0.0),
    5: (0.0, 2.719e-01, 3.789e-01, -2.34e-01, 6.182e-01, 1.806e+00, -4.048e+00, 0.0),
    6: (0.0, -3.949e-01, 1.686e-01, 1.194e-01, -4.405e-01, 1.206e-01, 1.01e+00, 1.062e+00),
    7: (7.681, -1.857e-01, -1.747e-01, 2.614e-02, -1.002e-01, 8.639e-02, 8.939e-02, -6.472e-02),
    8: (-18.25, 1.212e-01, -1.689e-01, -1.225e-01, 9.822e-03, -4.558e-02, 2.101e-02, 0.0),
    9: (-3.759, 9.767e-03, 1.593e-01, -1.787e-01, 8.441e-02, -1.275e-02, -1.146e-03, 0.0),
    10: (0.0, -2.135e-01, 7.426e-02, 5.393e-04, 1.646e-04, -3.436e-04, -1.043e-04, 0.0),
    11: (-15.15, -1.918e-01, 9.146e-02, -2.977e-02, 4.657e-03, -3.577e-04, 2.641e-05, -1.253e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9134506B2/example-1")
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
