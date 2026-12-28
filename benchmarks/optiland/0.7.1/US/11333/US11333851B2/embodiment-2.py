"""US11333851B2/embodiment-2: miniature camera lens, 6 elements, 3.702 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.702 / 2.2
HALF_FIELD = 41.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (2.172, 0.269, (1.6713, 19.24)),
    (2.363, 0.039, None),
    (3.005, 0.538, (1.5449, 55.93)),
    (-3.16, 0.035, None),  # 5
    (-16.551, 0.534, (1.6713, 19.24)),
    (2.855, 0.261, None),
    (18.257, 0.319, (1.651, 21.51)),
    (-177.406, 0.4, None),
    (-4.453, 0.558, (1.5449, 55.93)),  # 10
    (-1.063, 0.303, None),
    (13.596, 0.551, (1.5449, 55.93)),
    (1.148, 0.902, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29595, -4.4237e-02, -1.8238e-01, 5.0954e-01, -3.3402e-01, -1.7374e+00, 3.362e+00, -1.7896e+00),
    3: (-2.3916, -8.9507e-02, -3.9193e-03, -3.7303e-02, -6.5462e-02, 3.97e-02, 1.228e-01, -1.436e-01),
    4: (0.65576, -4.0432e-02, 5.16e-02, -6.6446e-02, 1.2666e-01, 3.4392e-02, -1.4768e-01, 4.9843e-02),
    5: (0.53972, 9.5445e-03, -3.1415e-02, -8.4062e-03, 3.366e-02, 4.8724e-02, -3.5611e-02, 0.0),
    6: (0.0, -6.1656e-02, -6.3937e-02, 1.9377e-02, -4.0547e-02, 1.4116e-03, 2.6877e-02, 0.0),
    7: (-10.231, 4.249e-03, -7.0133e-03, -5.7388e-03, -5.3891e-04, 8.1656e-04, -6.963e-04, -1.2487e-03),
    8: (0.0, -8.0107e-02, 2.2643e-02, 1.4309e-02, 6.728e-04, -1.7657e-03, -2.251e-03, 2.5874e-04),
    9: (0.0, -9.7073e-02, 3.7348e-03, -8.467e-04, 5.752e-03, 8.5784e-05, 4.6735e-04, 1.0205e-03),
    10: (7.1578, -2.3071e-02, -8.1258e-03, 5.2623e-03, -4.7379e-03, 1.4718e-03, -6.3135e-05, 1.7137e-04),
    11: (-3.1433, -5.6849e-02, 1.8494e-02, 5.4439e-03, -1.3747e-03, 6.5267e-05, -1.1448e-05, -8.5797e-06),
    12: (0.0, -5.5593e-02, 1.2741e-02, -1.2842e-03, 8.0483e-05, -3.1003e-06, -1.9883e-07, 2.4943e-08),
    13: (-5.5194, -3.6819e-02, 7.8559e-03, -1.2461e-03, 9.6978e-05, -1.3488e-06, -3.9948e-07, 2.4608e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11333851B2/embodiment-2")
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
