"""US9417432B2/example-7: miniature camera lens, 5 elements, 4.553 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.553 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.34, None),  # 1: stop
    (1.97, 0.751, (1.5438, 55.57)),
    (-5.52, 0.027, None),
    (-100.0, 0.2, (1.6349, 23.97)),
    (2.455, 0.485, None),  # 5
    (38.581, 0.707, (1.5346, 56.16)),
    (-18.504, 0.645, None),
    (61.924, 0.572, (1.5348, 55.66)),
    (-2.215, 0.541, None),
    (90.341, 0.502, (1.5348, 55.66)),  # 10
    (1.523, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.588, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 5.259e-03, -1.693e-03, -7.669e-03, 1.418e-02, -7.336e-03, 0.0, 0.0),
    3: (0.0, 1.809e-01, -2.948e-01, 3.757e-01, -2.752e-01, 7.485e-02, 0.0, 0.0),
    4: (0.0, 7.803e-02, -1.536e-01, 2.837e-01, -2.602e-01, 8.219e-02, 0.0, 0.0),
    5: (0.0, -7.981e-02, 1.082e-01, -3.041e-02, -2.765e-02, 1.875e-02, 0.0, 0.0),
    6: (0.0, -6.016e-02, -1.691e-02, 3.888e-02, -2.942e-02, 1.076e-02, 0.0, 0.0),
    7: (0.0, -4.344e-02, -3.061e-02, 2.961e-02, -1.435e-02, 3.43e-03, 0.0, 0.0),
    8: (0.0, 3.916e-02, -3.532e-02, 1.142e-02, -2.645e-03, 2.651e-04, 0.0, 0.0),
    9: (-6.693, 3.208e-02, -1.721e-02, 5.612e-03, -1.128e-03, 1.326e-04, -7.226e-06, 0.0),
    10: (0.0, -1.249e-01, 3.231e-02, -2.817e-03, 8.737e-05, -2.188e-05, 4.143e-06, -2.108e-07),
    11: (-5.759, -7.037e-02, 2.466e-02, -6.182e-03, 1.036e-03, -1.112e-04, 6.733e-06, -1.706e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-7")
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
