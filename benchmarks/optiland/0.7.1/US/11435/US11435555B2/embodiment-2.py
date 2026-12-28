"""US11435555B2/embodiment-2: miniature camera lens, 5 elements, 4.279 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.279 / 1.56
HALF_FIELD = 24.77

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.468, None),  # 1: stop
    (2.207, 0.752, (1.545, 55.81)),
    (55.349, 0.489, None),
    (10.215, 0.421, (1.67, 19.39)),
    (3.419, 1.061, None),  # 5
    (6.601, 1.015, (1.545, 55.81)),
    (-3.31, 0.061, None),
    (-58.098, 0.708, (1.67, 19.39)),
    (-3.447, 0.238, None),
    (-7.689, 0.23, (1.545, 55.81)),  # 10
    (1.337, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.013808, 1.1022e-05, 1.3438e-02, -4.0097e-02, 7.8845e-02, -9.5902e-02, 7.3525e-02, -3.4646e-02, 9.1888e-03, -1.0586e-03),
    3: (97.971, -4.7749e-03, 4.3658e-03, -6.1504e-03, 1.7159e-02, -3.1093e-02, 3.1609e-02, -1.8497e-02, 5.8167e-03, -7.7248e-04),
    4: (-56.73, -6.1408e-02, 1.6309e-02, -4.4342e-03, 5.7954e-03, -1.6262e-02, 2.2973e-02, -1.7261e-02, 6.785e-03, -1.1058e-03),
    5: (-11.069, -2.8568e-02, 2.0155e-02, -3.6293e-02, 9.9489e-02, -1.6431e-01, 1.6951e-01, -1.0492e-01, 3.591e-02, -5.1695e-03),
    6: (-98.829, 2.1209e-02, -5.8141e-02, 8.0592e-02, -1.0078e-01, 8.8708e-02, -5.1769e-02, 1.8776e-02, -3.7282e-03, 3.0684e-04),
    7: (-0.81459, -1.147e-01, 1.172e-01, -9.608e-02, 4.5915e-02, -1.1538e-02, -6.441e-04, 1.6892e-03, -5.6649e-04, 6.9867e-05),
    8: (82.966, -6.9805e-02, 1.0303e-01, -1.6445e-01, 1.8426e-01, -1.4347e-01, 6.9741e-02, -1.9889e-02, 2.9205e-03, -1.6209e-04),
    9: (-24.219, 1.1984e-01, -1.6193e-01, 5.4547e-02, 5.5002e-02, -6.9259e-02, 3.2394e-02, -7.7377e-03, 9.369e-04, -4.568e-05),
    10: (8.8594, -4.8325e-02, -2.1097e-01, 2.0392e-01, -1.3609e-02, -7.1458e-02, 4.5772e-02, -1.2915e-02, 1.7872e-03, -9.8766e-05),
    11: (-3.0012, -2.1055e-01, 1.079e-01, -2.6845e-02, 1.8391e-03, -6.0494e-05, 4.0625e-04, -1.584e-04, 2.2604e-05, -1.1468e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11435555B2/embodiment-2")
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
