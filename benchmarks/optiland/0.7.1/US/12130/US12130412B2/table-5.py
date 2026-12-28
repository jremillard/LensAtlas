"""US12130412B2/table-5: miniature camera lens, 5 elements, 3.681 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.681 / 2.06
HALF_FIELD = 41.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.215, None),  # 1: stop
    (1.342, 0.539, (1.5444, 55.82)),
    (5.349, 0.018, None),
    (6.211, 0.208, (1.67, 19.39)),
    (2.727, 0.356, None),  # 5
    (-5.178, 0.369, (1.5444, 55.82)),
    (-5.536, 0.365, None),
    (-74.375, 0.344, (1.5444, 55.82)),
    (-3.027, 1.026, None),
    (1.298, 0.343, (1.5346, 55.69)),  # 10
    (0.646, 0.3, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.288, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3464, 6.9625e-02, 3.7082e-02, -2.9623e-01, 1.5387e+00, -4.9884e+00, 9.785e+00, -1.1705e+01, 7.7997e+00, -2.2353e+00),
    3: (3.4371, -4.3487e-01, 1.2134e+00, -9.8621e-01, -3.5325e+00, 1.2053e+01, -1.6441e+01, 1.0671e+01, -2.2245e+00, -4.9673e-01),
    4: (-79.872, -2.1949e-01, 5.4481e-01, 3.054e+00, -1.9647e+01, 5.5603e+01, -9.4136e+01, 9.9377e+01, -6.0828e+01, 1.6477e+01),
    5: (3.6291, 5.1756e-02, 1.4637e-01, 1.5499e+00, -1.0138e+01, 3.0271e+01, -5.0093e+01, 4.943e+01, -2.891e+01, 9.1662e+00),
    6: (-57.17, -1.8343e-01, -1.1168e-01, 3.4599e-01, -3.1752e+00, 1.3582e+01, -3.4847e+01, 5.2819e+01, -4.4769e+01, 1.6228e+01),
    7: (3.0258, -1.8104e-01, 2.561e-02, -3.8437e-01, 1.4615e+00, -4.039e+00, 6.4501e+00, -5.8122e+00, 2.6876e+00, -4.9596e-01),
    8: (99.999, -8.0435e-02, -4.2779e-02, -3.1579e-03, 5.0324e-02, -6.4183e-02, 3.7161e-02, -1.0467e-02, 1.7022e-03, -5.4611e-05),
    9: (-0.43761, -7.1674e-02, 7.2613e-02, -9.9776e-02, 1.3243e-01, -9.5267e-02, 3.7615e-02, -8.5093e-03, 1.0404e-03, -4.4874e-05),
    10: (-100.0, -6.4798e-01, 5.7226e-01, -2.9533e-01, 1.0583e-01, -2.683e-02, 4.6689e-03, -5.2506e-04, 3.4134e-05, -9.7099e-07),
    11: (-8.7624, -2.6428e-01, 1.9913e-01, -9.9857e-02, 3.378e-02, -7.6872e-03, 1.149e-03, -1.0736e-04, 5.667e-06, -1.291e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12130412B2/table-5")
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
