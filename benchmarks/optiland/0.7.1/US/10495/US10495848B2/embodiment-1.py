"""US10495848B2/embodiment-1: miniature camera lens, 6 elements, 3.746 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.746 / 1.8
HALF_FIELD = 43.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.118, None),  # 1: stop
    (2.741, 0.616, (1.544, 56.1)),
    (6.433, 0.064, None),
    (5.529, 0.526, (1.703651, 53.2)),
    (-24.268, 0.087, None),  # 5
    (-4.877, 0.338, (1.615, 25.3)),
    (-2.568, 0.125, None),
    (-1.481, 0.248, (1.615, 25.3)),
    (-11.706, 0.053, None),
    (5.569, 0.923, (1.71, 64.44)),  # 10
    (-2.139, 0.777, None),
    (-2.289, 0.519, (1.526, 53.1)),
    (3.434, 0.45, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.316, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1238, -1.3805123e-02, -2.2448681e-02, 4.59387e-05, -2.2166913e-02, 3.0191684e-02, -1.6419548e-02, 9.23443e-04),
    3: (20.427, -2.0653858e-01, 6.6300881e-02, -2.685536e-02, 1.1021177e-02, -1.655978e-03, -2.300703e-03, 7.94407e-06),
    4: (18.307, -1.7848152e-01, 2.7297274e-02, 1.9085656e-02, -2.0627559e-02, 1.0426115e-02, -1.2097882e-02, 7.77135e-04),
    5: (5.749, -1.0039363e-01, -1.6723803e-01, 1.6412296e-01, -5.1941211e-02, 2.897416e-03, -1.14998e-03, 2.24499e-04),
    6: (9.3107, -5.9255999e-02, -1.7459436e-01, 1.3693477e-01, 4.040311e-03, -9.304047e-03, -3.161017e-03, 1.089778e-03),
    7: (-2.1132, -3.3251285e-02, -8.4987118e-02, 8.3777506e-02, -1.7673857e-02, 2.626386e-03, -2.143612e-03, 3.4258e-04),
    8: (-0.19162, -1.2633659e-02, 5.8159045e-02, 2.780978e-02, -1.3554563e-02, -5.348281e-03, 2.4e-03, 1.68e-05),
    9: (-24.753, -7.3575048e-02, 8.1804374e-02, -1.7055372e-02, -4.89647e-04, 1.172984e-03, -1.57e-04, -7.61e-06),
    10: (10.36, -5.0765478e-02, 2.1806027e-02, -2.1823133e-02, 7.065685e-03, -9.19e-04, -2.81e-06, 6.85e-05),
    11: (-0.013911, 9.45528e-02, -2.9324874e-02, 2.724453e-03, -8e-05, -2.32e-04, 7.58e-05, 1.73e-05),
    12: (-0.38524, 9.45528e-02, -5.5487414e-02, 2.4270226e-02, -7.27191e-03, 9.35001e-04, 1.57e-04, -3.76e-05),
    13: (-0.65177, 3.6439696e-02, 6.69448e-03, -4.20586e-04, -4.37e-05, 1.12e-05, -8.26e-07, 1.79e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10495848B2/embodiment-1")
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
