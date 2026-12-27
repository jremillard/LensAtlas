"""US11237367B2/embodiment-2: miniature camera lens, 7 elements, 6.836 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.836 / 1.75
HALF_FIELD = 40.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.887, None),  # 1: stop
    (2.56, 1.036, (1.545, 55.81)),
    (12.98, 0.085, None),
    (14.919, 0.24, (1.67, 19.39)),
    (5.401, 0.529, None),  # 5
    (25.559, 0.311, (1.67, 19.39)),
    (16.636, 0.217, None),
    (130.188, 0.609, (1.545, 55.81)),
    (-19.289, 0.617, None),
    (4.865, 0.44, (1.5661, 37.71)),  # 10
    (4.251, 0.53, None),
    (3.965, 0.595, (1.545, 55.81)),
    (17.467, 0.977, None),
    (-18.088, 0.565, (1.5346, 55.69)),
    (3.766, 0.305, None),  # 15
    (INF, 0.21, (1.5163, 64.14)),
    (INF, 0.634, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.5658e-04, 2.5608e-03, -3.53e-03, 3.7462e-03, -2.6415e-03, 1.1824e-03, -3.1947e-04, 4.7266e-05, -2.9399e-06),
    3: (0.0, 9.4766e-03, -2.0859e-02, 3.0753e-02, -2.9463e-02, 1.8201e-02, -7.1431e-03, 1.7165e-03, -2.2991e-04, 1.3114e-05),
    4: (0.0, 2.3205e-02, -2.9973e-02, 4.7302e-02, -4.9733e-02, 3.4105e-02, -1.485e-02, 3.9583e-03, -5.8812e-04, 3.7211e-05),
    5: (0.0, 2.1218e-02, -8.9271e-03, 1.4386e-02, -1.3079e-02, 7.513e-03, -2.0427e-03, 4.5983e-06, 1.2957e-04, -2.0697e-05),
    6: (0.0, -1.8728e-02, 3.2219e-03, -1.4516e-02, 2.4826e-02, -2.3396e-02, 1.3679e-02, -4.8463e-03, 9.577e-04, -8.0993e-05),
    7: (0.0, -2.2629e-02, 3.4807e-03, -8.1608e-03, 8.2613e-03, -4.7758e-03, 2.2e-03, -7.6731e-04, 1.6973e-04, -1.6556e-05),
    8: (0.0, -1.9356e-02, 1.5432e-02, -3.7395e-02, 4.4814e-02, -3.4576e-02, 1.72e-02, -5.2499e-03, 8.8878e-04, -6.3402e-05),
    9: (0.0, -2.0594e-02, 5.7437e-03, -3.4074e-03, -4.9727e-04, 1.3072e-03, -6.6694e-04, 1.732e-04, -2.4043e-05, 1.4249e-06),
    10: (0.0, -4.8893e-02, 1.9487e-02, -5.0754e-03, -6.2598e-04, 9.2043e-04, -3.1143e-04, 5.4236e-05, -5.0043e-06, 1.9341e-07),
    11: (0.0, -6.1779e-02, 1.9849e-02, -3.8908e-03, -3.0543e-04, 3.6669e-04, -8.6899e-05, 1.0078e-05, -5.9379e-07, 1.4237e-08),
    12: (-1.0, -8.9863e-03, -1.0718e-02, 6.812e-03, -2.5014e-03, 5.7826e-04, -9.0428e-05, 9.1798e-06, -5.2839e-07, 1.2808e-08),
    13: (0.0, 1.3967e-02, -1.4708e-02, 5.7302e-03, -1.3582e-03, 1.9098e-04, -1.605e-05, 7.9396e-07, -2.1265e-08, 2.3552e-10),
    14: (0.0, -5.6631e-02, 2.9557e-03, 1.6589e-03, -3.4845e-04, 3.3016e-05, -1.7982e-06, 5.7978e-08, -1.0306e-09, 7.7833e-12),
    15: (-0.41307, -5.5459e-02, 9.2598e-03, -1.278e-03, 1.4682e-04, -1.3123e-05, 8.0912e-07, -3.1204e-08, 6.6773e-10, -6.0089e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237367B2/embodiment-2")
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
