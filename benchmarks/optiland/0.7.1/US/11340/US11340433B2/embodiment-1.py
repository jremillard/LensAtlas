"""US11340433B2/embodiment-1: miniature camera lens, 6 elements, 3.962 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.962 / 1.69
HALF_FIELD = 35.765

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.496, None),  # 1: stop
    (1.688, 0.646, (1.5467, 55.82)),
    (5.664, 0.354, None),
    (5.918, 0.23, (1.6686, 20.53)),
    (2.272, 0.113, None),  # 5
    (11.358, 0.434, (1.5467, 55.82)),
    (-7.553, 0.126, None),
    (13.247, 0.396, (1.6422, 23.83)),
    (-149.717, 0.529, None),
    (16.942, 0.406, (1.5467, 55.82)),  # 10
    (-1.957, 0.336, None),
    (-9.317, 0.3, (1.5375, 56.12)),
    (1.305, 0.47, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.348, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.036087, -7.1999e-04, 4.4234e-03, 2.4454e-02, -1.3901e-01, 3.6036e-01, -5.0454e-01, 4.0319e-01, -1.7274e-01, 3.115e-02),
    3: (8.4725, -3.009e-02, 7.0304e-03, 4.1841e-02, -1.1996e-01, 2.1985e-01, -2.5991e-01, 1.9697e-01, -8.7267e-02, 1.7655e-02),
    4: (16.114, -2.437e-01, 1.1989e-01, -7.4213e-02, 5.105e-01, -1.3193e+00, 1.7199e+00, -1.2863e+00, 5.2522e-01, -9.0658e-02),
    5: (-11.35, -5.7653e-02, 8.3168e-03, -1.0096e-01, 7.4031e-01, -1.6881e+00, 2.1399e+00, -1.5969e+00, 6.6609e-01, -1.2241e-01),
    6: (89.183, 6.0383e-02, -1.7107e-02, -2.9136e-01, 5.4022e-01, -2.3986e-01, -5.781e-01, 1.0698e+00, -6.8531e-01, 1.545e-01),
    7: (-99.0, -1.5666e-01, 4.1634e-01, -1.1786e+00, 2.7371e+00, -4.8305e+00, 5.7299e+00, -4.2261e+00, 1.7608e+00, -3.1476e-01),
    8: (-10.538, -2.7654e-01, 2.5342e-01, -2.3294e-01, -3.8935e-01, 1.8429e+00, -3.3312e+00, 3.2399e+00, -1.6517e+00, 3.4705e-01),
    9: (99.0, -1.8498e-01, -3.2914e-03, 2.7385e-01, -8.1276e-01, 1.3323e+00, -1.3526e+00, 8.3377e-01, -2.8562e-01, 4.1615e-02),
    10: (-92.153, 1.4755e-02, -1.1873e-01, 6.3283e-02, 7.4126e-02, -2.0168e-01, 1.8813e-01, -8.9659e-02, 2.1897e-02, -2.1722e-03),
    11: (-1.3179, 1.4318e-01, -2.1795e-01, 1.6315e-01, -2.3138e-02, -9.2557e-02, 9.0732e-02, -3.7235e-02, 7.3123e-03, -5.6669e-04),
    12: (6.5055, -4.191e-01, 3.7712e-01, -2.8446e-01, 1.8719e-01, -1.0788e-01, 4.8181e-02, -1.3919e-02, 2.2398e-03, -1.5318e-04),
    13: (-8.435, -2.1582e-01, 2.0092e-01, -1.3643e-01, 6.4208e-02, -2.0801e-02, 4.4963e-03, -6.1427e-04, 4.7563e-05, -1.5738e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340433B2/embodiment-1")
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
