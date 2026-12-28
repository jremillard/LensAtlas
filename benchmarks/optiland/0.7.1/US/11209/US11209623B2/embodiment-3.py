"""US11209623B2/embodiment-3: miniature camera lens, 6 elements, 3.717 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.717 / 2.03
HALF_FIELD = 40.935

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.358, 0.249, (1.6713, 19.24)),
    (2.927, 0.033, None),
    (3.432, 0.629, (1.5449, 55.93)),
    (-3.707, 0.03, None),  # 5
    (4.251, 0.327, (1.6713, 19.24)),
    (1.97, 0.487, None),
    (-3.553, 0.317, (1.651, 21.51)),
    (-9.124, 0.161, None),
    (-12.97, 0.538, (1.5449, 55.93)),  # 10
    (-1.217, 0.593, None),
    (-12.875, 0.335, (1.5449, 55.93)),
    (1.612, 0.764, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9929, -6.1326e-02, -1.5101e-01, 2.1177e-01, -6.9095e-02, -5.751e-01, 9.1397e-01, -4.1153e-01),
    3: (0.022274, -9.0868e-02, -4.5953e-02, 3.1267e-03, -2.2261e-02, 1.734e-02, 3.6673e-02, -3.4456e-02),
    4: (5.6565, 1.5864e-02, 5.7846e-02, -6.3436e-02, 3.9401e-02, 1.4392e-02, -2.9317e-02, 9.662e-03),
    5: (1.7499, 6.8473e-03, -2.1683e-02, 3.9134e-02, 9.3555e-03, 4.0186e-05, -1.5488e-02, 1.0809e-02),
    6: (0.0, -1.0178e-01, -4.2883e-02, 9.6384e-03, 1.7895e-02, 5.504e-03, -1.9164e-02, 1.3137e-02),
    7: (-4.9482, 5.3888e-03, -3.9175e-02, 2.3497e-02, 1.2937e-02, -7.8857e-03, -1.1972e-02, 7.3454e-03),
    8: (-2.4413, -1.2106e-01, 5.451e-02, 1.5823e-03, -5.4006e-03, 8.3082e-03, 1.9793e-02, -1.6228e-02),
    9: (0.0, -2.0007e-01, 2.1388e-02, 1.3723e-02, 3.9518e-04, 4.0573e-04, 1.8193e-03, 1.5692e-03),
    10: (32.495, -1.0366e-01, -3.5793e-02, 2.8468e-02, 3.0527e-03, -4.058e-03, -1.4636e-03, 6.3724e-04),
    11: (-3.1815, -4.1651e-02, 2.2634e-02, -1.7816e-03, -2.0293e-03, 4.2767e-04, 3.408e-04, -1.2537e-04),
    12: (0.0, -3.6709e-02, 8.2832e-03, -6.5884e-04, 3.0545e-05, -1.41e-06, -1.1259e-07, 1.577e-08),
    13: (-7.7633, -3.5115e-02, 5.7124e-03, -7.4313e-04, 3.5297e-05, -4.1048e-07, -8.3415e-08, 1.2101e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209623B2/embodiment-3")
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
