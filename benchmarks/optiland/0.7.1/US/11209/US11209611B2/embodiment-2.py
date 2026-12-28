"""US11209611B2/embodiment-2: miniature camera lens, 6 elements, 3.733 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.733 / 2.03
HALF_FIELD = 40.805

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.338, 0.255, (1.6713, 19.24)),
    (2.731, 0.033, None),
    (3.064, 0.624, (1.5449, 55.93)),
    (-3.763, 0.03, None),  # 5
    (4.553, 0.332, (1.6713, 19.24)),
    (1.926, 0.42, None),
    (-4.633, 0.335, (1.651, 21.51)),
    (-10.745, 0.223, None),
    (-9.805, 0.53, (1.5449, 55.93)),  # 10
    (-1.219, 0.599, None),
    (-12.827, 0.336, (1.5449, 55.93)),
    (1.589, 0.773, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8853, -6.2092e-02, -1.5001e-01, 2.1152e-01, -5.47e-02, -5.8307e-01, 8.766e-01, -3.8259e-01),
    3: (-0.15338, -9.5298e-02, -4.7502e-02, -4.0168e-03, -3.0629e-02, 1.9676e-02, 4.4363e-02, -3.79e-02),
    4: (4.5714, 1.8769e-02, 5.0178e-02, -6.4702e-02, 4.1753e-02, 1.6851e-02, -2.7134e-02, 8.0862e-03),
    5: (0.59814, 9.8523e-03, -2.0718e-02, 5.405e-02, 3.7532e-03, -3.9206e-03, -1.6768e-02, 1.6745e-02),
    6: (0.0, -1.2346e-01, -3.8428e-02, -1.24e-03, 1.197e-02, 1.0118e-02, -1.1331e-02, 1.093e-02),
    7: (-6.0274, 8.3712e-03, -3.8981e-02, 2.3652e-02, 3.7516e-03, 2.0542e-04, -9.9248e-03, 4.8641e-03),
    8: (-1.496, -1.2136e-01, 7.6473e-02, 1.1444e-02, -9.1784e-03, -1.9067e-03, 1.6361e-02, -1.0987e-02),
    9: (0.0, -1.9334e-01, 3.3874e-02, 1.0988e-02, -8.8436e-04, -1.2974e-03, 1.6568e-03, 1.8603e-03),
    10: (-23.976, -8.9967e-02, -4.0077e-02, 2.5999e-02, 1.3918e-03, -4.5843e-03, -9.8617e-04, 7.7752e-04),
    11: (-3.2991, -4.4661e-02, 2.2188e-02, -2.3403e-03, -1.4287e-03, 4.167e-04, 3.4857e-04, -1.2378e-04),
    12: (0.0, -3.5594e-02, 8.1666e-03, -6.589e-04, 3.0898e-05, -1.2802e-06, -1.1405e-07, 1.4593e-08),
    13: (-7.7488, -3.5374e-02, 5.9503e-03, -7.6318e-04, 3.6738e-05, -2.9972e-07, -9.041e-08, 1.1107e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209611B2/embodiment-2")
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
