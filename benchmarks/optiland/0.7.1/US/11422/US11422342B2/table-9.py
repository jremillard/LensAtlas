"""US11422342B2/table-9: miniature camera lens, 6 elements, 3.349 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.349 / 1.8
HALF_FIELD = 42.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (1.604, 0.525, (1.5463, 55.99)),
    (4.037, 0.086, None),
    (2.824, 0.222, (1.6672, 20.41)),
    (2.043, 0.197, None),  # 5
    (6.485, 0.322, (1.5463, 55.99)),
    (136.328, 0.149, None),
    (2.718, 0.225, (1.6403, 23.97)),
    (2.604, 0.199, None),
    (-5.24, 0.792, (1.5463, 55.99)),  # 10
    (-0.943, 0.234, None),
    (-23.16, 0.397, (1.537, 56.12)),
    (0.983, 0.555, None),
    (INF, 0.2, (1.5168, 64.17)),
    (INF, 0.275, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.50799, -1.7245e-02, 5.1881e-02, -3.3055e-01, 9.9625e-01, -1.6317e+00, 1.3727e+00, -4.7091e-01),
    3: (-37.533, -1.0516e-01, 6.1872e-02, 7.0481e-01, -2.5726e+00, 4.0279e+00, -3.0255e+00, 8.0572e-01),
    4: (0.41118, -3.1603e-01, 1.1516e-01, 1.3403e+00, -4.5474e+00, 6.7942e+00, -4.8974e+00, 1.2458e+00),
    5: (-3.0344, -1.6174e-01, 1.0731e-01, 6.4231e-01, -2.151e+00, 2.8657e+00, -1.9189e+00, 5.3454e-01),
    6: (-9.4247, -1.9977e-02, -2.1156e-01, 6.1098e-01, -1.2361e+00, 1.3002e+00, -1.2849e+00, 8.6539e-01),
    7: (-89.984, -7.815e-02, -7.2275e-01, 3.2075e+00, -7.6423e+00, 1.0109e+01, -7.349e+00, 2.3778e+00),
    8: (1.0361, -3.5468e-01, -1.3017e-01, 6.1498e-01, -8.3757e-01, 4.3205e-01, 1.0337e-01, -1.1554e-01),
    9: (-38.468, 2.7971e-02, -5.9828e-01, 1.0939e+00, -1.2373e+00, 8.9839e-01, -3.5086e-01, 5.4279e-02),
    10: (11.171, 5.0544e-02, -3.9454e-02, -1.6666e-01, 2.6243e-01, -1.3678e-01, 3.0542e-02, -2.615e-03),
    11: (-5.2891, -2.3861e-01, 4.0836e-01, -5.2776e-01, 4.1626e-01, -1.7317e-01, 3.5713e-02, -2.909e-03),
    12: (90.692, -1.7392e-01, 7.931e-02, -5.9433e-02, 3.9236e-02, -1.2618e-02, 1.9047e-03, -1.1039e-04),
    13: (-6.7109, -1.0764e-01, 5.4492e-02, -2.266e-02, 5.9241e-03, -9.0669e-04, 7.1931e-05, -2.1513e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11422342B2/table-9")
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
