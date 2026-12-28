"""US9411130B2/embodiment-7: miniature camera lens, 6 elements, 7.487 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.487 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.142, 1.23, (1.53113, 55.75)),  # 1
    (-7.09, 0.1, None),
    (INF, 0.096, None),  # 3: stop
    (5.075, 0.79, (1.65055, 21.53)),
    (2.422, 0.717, None),  # 5
    (20.211, 0.88, (1.53113, 55.75)),
    (-33.725, 0.15, None),
    (11.091, 0.59, (1.65055, 21.53)),
    (11.078, 0.709, None),
    (-35.467, 1.25, (1.53113, 55.75)),  # 10
    (-1.98, 0.348, None),
    (-8.46, 0.58, (1.53113, 55.75)),
    (2.153, 0.56, None),
    (INF, 0.8, (1.5168, 64.2)),
    (INF, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.881e-03, -9.539e-04, 7.813e-05, -1.952e-05, 0.0),
    2: (0.0, 1.624e-03, 2.548e-04, -2.875e-04, 2.044e-05, 0.0),
    4: (0.0, -1.179e-02, 5.452e-03, -1.029e-03, 8.013e-05, 0.0),
    5: (0.0, -2.911e-02, 6.343e-03, -1.146e-03, 5.777e-05, 0.0),
    6: (0.0, -1.197e-03, -3.133e-04, 5.696e-05, 4.371e-05, 0.0),
    7: (0.0, -1.278e-02, 6.894e-04, -9.357e-05, 3.253e-05, 0.0),
    8: (0.0, -2.583e-02, 8.841e-04, 5.451e-04, -5.395e-05, 0.0),
    9: (0.0, -2.217e-02, 1.304e-03, 1.998e-04, -8.668e-06, 0.0),
    10: (0.0, -1.085e-02, 8.879e-04, -6.95e-05, 2.989e-06, 0.0),
    11: (-5.707, -1.022e-02, 2.995e-03, -2.205e-04, 4.113e-06, 0.0),
    12: (1.89, -9.593e-03, 1.895e-03, -1.026e-04, 1.916e-06, 0.0),
    13: (-9.819, -1.151e-02, 1.127e-03, -8.205e-05, 3.042e-06, -4.73e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9411130B2/embodiment-7")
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
