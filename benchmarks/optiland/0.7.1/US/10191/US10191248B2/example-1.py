"""US10191248B2/example-1: miniature camera lens, 7 elements, 6.68 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.68 / 1.64
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.76, None),  # 1: stop
    (3.162, 1.092, (1.5438, 55.57)),
    (-77.658, 0.025, None),
    (4.406, 0.351, (1.6391, 23.25)),
    (2.552, 0.864, None),  # 5
    (34.655, 0.609, (1.5348, 55.66)),
    (-17.567, 0.025, None),
    (-30.731, 0.686, (1.5348, 55.66)),
    (-38.0, 0.614, None),
    (-11.066, 0.642, (1.5348, 55.66)),  # 10
    (-2.601, 0.025, None),
    (-14.102, 1.267, (1.6142, 25.58)),
    (99.0, 0.469, None),
    (-99.0, 0.687, (1.5348, 55.66)),
    (2.923, 0.335, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.299e-03, -5.531e-04, 3.058e-04, -3.081e-05, 0.0, 0.0, 0.0),
    3: (0.0, 4.55e-03, 2.091e-03, -7.995e-04, 6.345e-05, 0.0, 0.0, 0.0),
    4: (0.0, -2.475e-02, 1.157e-02, -3.278e-03, 3.003e-04, 0.0, 0.0, 0.0),
    5: (0.0, -3.225e-02, 1.215e-02, -3.337e-03, 3.75e-04, 0.0, 0.0, 0.0),
    6: (0.0, -3.982e-03, -2.194e-03, 2.51e-04, -6.792e-05, 0.0, 0.0, 0.0),
    7: (0.0, -3.145e-03, -2.506e-03, 1.678e-04, -1.973e-05, 0.0, 0.0, 0.0),
    8: (0.0, -6.43e-03, -3.547e-08, 5.738e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -8.923e-03, -8.478e-04, -4.465e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -5.363e-03, 2.89e-03, -1.014e-03, 6.498e-05, 0.0, 0.0, 0.0),
    11: (-3.149, 8.674e-05, 2.087e-03, -5.79e-04, 4.455e-05, 0.0, 0.0, 0.0),
    12: (0.0, 4.862e-03, -6.707e-04, -9.472e-04, 3.047e-04, -4.211e-05, 2.145e-06, 0.0),
    13: (0.0, 5.257e-03, -4.149e-03, 8.861e-04, -1.126e-04, 8.775e-06, -3.873e-07, 7.362e-09),
    14: (0.0, -2.402e-02, 9.619e-04, 3.871e-04, -5.234e-05, 2.665e-06, -5.661e-08, 3.397e-10),
    15: (-6.629, -1.964e-02, 2.664e-03, -2.455e-04, 1.429e-05, -4.629e-07, 6.229e-09, -2.369e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191248B2/example-1")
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
