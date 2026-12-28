"""US9411130B2/embodiment-1: miniature camera lens, 6 elements, 7.498 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.498 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.667, 1.19, (1.53113, 55.75)),  # 1
    (-80.507, 0.1, None),
    (INF, 0.132, None),  # 3: stop
    (4.798, 0.59, (1.65055, 21.53)),
    (2.563, 0.555, None),  # 5
    (6.76, 0.79, (1.53113, 55.75)),
    (8.865, 0.359, None),
    (6.961, 0.6, (1.65055, 21.53)),
    (7.026, 0.619, None),
    (75.695, 1.48, (1.53113, 55.75)),  # 10
    (-1.898, 0.389, None),
    (-10.713, 0.58, (1.53113, 55.75)),
    (2.024, 0.617, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -6.204e-05, -2.657e-04, 4.307e-05, -8.312e-06, 0.0),
    2: (0.0, -1.251e-04, 8.686e-04, -2.165e-04, 1.357e-05, 0.0),
    4: (0.0, -1.678e-02, 4.453e-03, -6.996e-04, 4.607e-05, 0.0),
    5: (0.0, -2.504e-02, 4.53e-03, -6.508e-04, 3.205e-05, 0.0),
    6: (0.0, -5.398e-03, 4.154e-04, -2.368e-04, 6.189e-05, 0.0),
    7: (0.0, -1.484e-02, 2.35e-03, -5.439e-04, 6.122e-05, 0.0),
    8: (0.0, -2.657e-02, 1.627e-03, 2.532e-04, -3.077e-05, 0.0),
    9: (0.0, -2.144e-02, 1.133e-03, 1.173e-04, -9.377e-06, 0.0),
    10: (0.0, -4.398e-03, 2.695e-04, -3.881e-05, -2.918e-06, 0.0),
    11: (-5.22, -9.87e-03, 2.289e-03, -1.138e-04, -1.438e-06, 0.0),
    12: (0.0175, -1.266e-02, 1.817e-03, -7.123e-05, 3.204e-07, 0.0),
    13: (-8.679, -1.155e-02, 1.286e-03, -1.071e-04, 4.861e-06, -9.3e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-1")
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
