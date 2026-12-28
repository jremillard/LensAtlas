"""US10598901B2/embodiment-2: miniature camera lens, 6 elements, 4.03 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.03 / 2.2
HALF_FIELD = 43.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.098, 0.411, (1.5449, 55.93)),
    (10.863, 0.04, None),
    (4.645, 0.24, (1.8467, 23.78)),
    (3.432, 0.393, None),  # 5
    (-3.901, 0.23, (1.6713, 19.24)),
    (-12.976, 0.058, None),
    (7.644, 0.493, (1.7292, 54.68)),
    (-11.585, 0.776, None),
    (13.166, 0.599, (1.5352, 56.09)),  # 10
    (-2.221, 0.816, None),
    (-1.62, 0.31, (1.5352, 56.09)),
    (6.774, 0.129, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14827, 1.4382e-02, 7.799e-03, -1.2713e-02, 1.8779e-02, -4.6716e-03, -2.7182e-03, 3.9225e-03),
    3: (-48.912, 9.4481e-03, -9.2437e-04, 2.0395e-02, 7.1034e-04, -1.2381e-02, 9.8564e-03, 8.088e-03),
    4: (-16.785, -2.8813e-02, -4.449e-03, 1.4344e-02, 1.0036e-02, -8.9955e-04, -2.1572e-03, 1.704e-03),
    5: (0.58281, -6.2548e-02, -1.0347e-02, -4.8012e-04, 3.5313e-03, 2.3439e-03, 5.9397e-03, -9.971e-03),
    6: (9.6717, -1.4807e-02, -2.0872e-02, -2.2488e-02, 4.2565e-03, -1.0194e-02, -1.3117e-02, 1.7262e-02),
    7: (61.067, -3.6787e-02, 4.3872e-02, 1.513e-02, -2.0807e-02, 1.39e-03, -2.5545e-03, 2.8939e-03),
    8: (2.9186, -9.5412e-02, 5.2508e-02, -2.1605e-03, -2.5396e-03, -1.0382e-04, -2.3448e-04, 3.088e-04),
    9: (-9.4849, -6.876e-02, -2.0282e-03, -7.6822e-04, 3.4055e-03, -3.2699e-04, 1.5853e-04, 1.8734e-04),
    10: (44.475, -2.5175e-02, 3.559e-03, -3.7675e-03, 2.4054e-04, -2.8279e-05, -7.8886e-07, 2.6256e-06),
    11: (-0.36657, 3.1758e-02, 4.8289e-03, -1.8872e-03, 2.6978e-04, -3.1023e-06, -3.6846e-07, -2.1482e-07),
    12: (-3.0133, -3.987e-02, 8.2725e-03, 1.3649e-04, -6.6315e-05, -7.313e-06, 1.3242e-06, -4.5074e-08),
    13: (3.6248, -3.0727e-02, 3.37e-03, -2.7243e-04, 4.7025e-06, -4.3534e-06, 8.0863e-07, -4.2536e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10598901B2/embodiment-2")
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
