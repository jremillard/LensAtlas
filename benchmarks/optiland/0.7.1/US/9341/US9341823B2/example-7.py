"""US9341823B2/example-7: miniature camera lens, 5 elements, 2.839 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.839 / 2.41
HALF_FIELD = 38.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.008, 0.456, (1.544, 55.57)),
    (42.064, 0.033, None),
    (-6.408, 0.21, (1.639, 23.25)),
    (4.99, 0.295, None),  # 5
    (95.0, 0.23, (1.535, 55.66)),
    (30.114, 0.274, None),
    (-1.895, 0.292, (1.639, 23.25)),
    (-2.595, 0.03, None),
    (1.061, 0.539, (1.535, 55.66)),  # 10
    (0.891, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.806e-02, 2.877e-01, -1.768e+00, 3.86e+00, -4.148e+00, -4.355e+00, 0.0),
    3: (0.0, -2.978e-02, -1.972e+00, 1.209e+01, -4.19e+01, 5.998e+01, -2.499e+01, 0.0),
    4: (-262.2, 8.556e-02, -1.237e+00, 1.113e+01, -4.195e+01, 6.417e+01, -2.377e+01, 0.0),
    5: (56.59, 1.73e-01, 8.373e-01, -2.953e+00, 1.08e+01, -2.938e+01, 3.811e+01, 0.0),
    6: (0.0, -2.12e-01, -2.195e-01, -1.012e+01, 7.791e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.142e-01, -2.396e+00, 3.28e+00, 5.637e+00, -2.494e+01, 3.177e+01, -1.401e+01),
    8: (-20.11, 1.48e+00, -5.356e+00, 1.081e+01, -1.631e+01, 1.661e+01, -1.047e+01, 3.062e+00),
    9: (-6.981, 8.858e-01, -2.096e+00, 2.373e+00, -1.75e+00, 7.937e-01, -1.777e-01, 1.058e-02),
    10: (-4.876, -6.458e-01, 4.483e-01, -1.879e-01, 9.458e-02, -4.484e-02, 1.173e-02, -1.197e-03),
    11: (-5.237, -3.403e-01, 2.73e-01, -1.995e-01, 1.113e-01, -4.106e-02, 8.246e-03, -6.594e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-7")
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
