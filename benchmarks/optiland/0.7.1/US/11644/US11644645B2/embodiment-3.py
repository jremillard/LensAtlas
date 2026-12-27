"""US11644645B2/embodiment-3: wide-angle lens, 4 elements, 1.429 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.429 / 2.2
HALF_FIELD = 57.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.968, None),  # 1: stop
    (-8.838, 0.403, (1.5444, 55.82)),
    (4.017, 0.664, None),
    (-10.801, 0.51, (1.5444, 55.82)),
    (-11.939, 0.102, None),  # 5
    (1.231, 0.915, (1.5444, 55.82)),
    (-0.726, 0.183, None),
    (6.418, 0.283, (1.67, 19.39)),
    (0.803, 0.322, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.437, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (44.977, 4.1408e-01, -1.3888e-01, -9.279e-01, 3.5145e+00, -6.4819e+00, 7.2107e+00, -4.848e+00, 1.8148e+00, -2.9005e-01),
    3: (17.651, 6e-01, 8.1925e-01, -7.0663e+00, 9.0283e+00, 9.7309e+01, -5.0778e+02, 1.0874e+03, -1.1179e+03, 4.4791e+02),
    4: (93.149, -5.9616e-01, 5.1958e+00, -1.4084e+02, 1.6612e+03, -1.0384e+04, 2.471e+04, 4.9075e+04, -3.7931e+05, 5.8522e+05),
    5: (-239.41, -1.1651e+00, -2.2039e+00, 5.5324e+01, -5.6476e+02, 3.2967e+03, -1.1869e+04, 2.5852e+04, -3.1209e+04, 1.5972e+04),
    6: (-6.5256, -2.4566e-01, 4.126e-01, -2.015e-01, -6.587e+00, 2.6909e+01, -5.4341e+01, 6.3242e+01, -3.927e+01, 9.9555e+00),
    7: (-1.8564, 1.19e+00, -5.0444e+00, 1.7113e+01, -4.4094e+01, 7.7994e+01, -9.2523e+01, 7.0949e+01, -3.1892e+01, 6.3976e+00),
    8: (33.343, 5.2193e-01, -4.7314e+00, 1.2792e+01, -1.9994e+01, 1.1315e+01, 1.3496e+01, -2.6586e+01, 1.6488e+01, -3.6798e+00),
    9: (-1.1202, -7.9908e-01, 3.9634e-01, 5.5918e-01, -1.6419e+00, 1.9237e+00, -1.2585e+00, 4.7459e-01, -9.6312e-02, 8.1393e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11644645B2/embodiment-3")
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
