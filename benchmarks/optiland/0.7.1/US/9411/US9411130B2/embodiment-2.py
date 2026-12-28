"""US9411130B2/embodiment-2: miniature camera lens, 6 elements, 7.503 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.503 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.241, 1.33, (1.53113, 55.75)),  # 1
    (-18.951, 0.1, None),
    (INF, 0.21, None),  # 3: stop
    (9.379, 0.58, (1.65055, 21.53)),
    (2.893, 0.673, None),  # 5
    (10.288, 0.7, (1.53113, 55.75)),
    (15.119, 0.15, None),
    (15.722, 0.66, (1.65055, 21.53)),
    (20.888, 0.549, None),
    (506.532, 1.34, (1.53113, 55.75)),  # 10
    (-1.876, 0.358, None),
    (-9.261, 0.58, (1.53113, 55.75)),
    (2.018, 0.595, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.668e-04, 1.714e-04, -9.719e-06, 7.001e-06, 0.0),
    2: (0.0, 6.778e-03, -2.383e-04, -7.137e-05, 8.642e-06, 0.0),
    4: (0.0, -1.208e-02, 4.538e-03, -1.214e-03, 1.098e-04, 0.0),
    5: (0.0, -2.332e-02, 7.119e-03, -1.723e-03, 1.844e-04, 0.0),
    6: (0.0, -7.712e-03, -6.377e-04, -2.862e-06, -1.837e-05, 0.0),
    7: (0.0, -1.4e-02, 2.229e-04, -1.142e-04, 2.947e-05, 0.0),
    8: (0.0, -2.068e-02, 1.328e-03, 5.098e-04, -5.569e-05, 0.0),
    9: (0.0, -1.866e-02, 1.44e-03, 1.91e-04, -1.891e-05, 0.0),
    10: (0.0, -9.428e-03, 1.214e-03, -1.186e-04, 2.205e-06, 0.0),
    11: (-5.247, -1.01e-02, 3.01e-03, -2.261e-04, 4.775e-06, 0.0),
    12: (2.924, -1.079e-02, 1.945e-03, -1.012e-04, 1.908e-06, 0.0),
    13: (-8.894, -1.157e-02, 1.149e-03, -8.502e-05, 2.982e-06, -3.833e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-2")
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
