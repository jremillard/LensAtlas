"""US10816768B2/embodiment-2: miniature camera lens, 6 elements, 3.658 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.658 / 2.2
HALF_FIELD = 39.255

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.872, 0.22, (1.923, 18.897)),
    (1.448, 0.035, None),
    (1.314, 0.504, (1.545, 55.987)),
    (5.088, 0.171, None),  # 5
    (2.405, 0.254, (1.64, 23.529)),
    (2.329, 0.302, None),
    (-7.097, 0.494, (1.535, 56.093)),
    (-2.231, 0.392, None),
    (-0.891, 0.259, (1.661, 20.373)),  # 10
    (-1.091, 0.035, None),
    (1.699, 0.867, (1.535, 56.093)),
    (1.172, 0.863, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28691, -1.071e-01, 4.2569e-02, -3.41e-02, -2.3926e-02, 9.4626e-03, 1.0205e-01, -8.3698e-02),
    3: (-3.5268, -1.6879e-01, 1.7828e-01, -7.6102e-03, -2.4413e-01, 1.0114e-01, 3.9947e-01, -3.4701e-01),
    4: (0.58449, -3.1838e-01, 3.1258e-01, -1.8091e-01, -1.2842e-01, 1.1703e-01, 1.3869e-01, -1.7255e-01),
    5: (-74.559, -3.6492e-02, 2.2368e-03, -6.2334e-02, -2.7185e-02, 9.4092e-02, 1.3936e-02, -2.4683e-02),
    6: (-3.0801, -1.9034e-01, -2.3926e-02, -8.8054e-02, 6.311e-02, 1.0253e-01, -4.6764e-02, 2.0736e-02),
    7: (-1.1777, -9.3862e-02, -6.715e-02, 5.7737e-02, 8.2559e-02, -5.2637e-02, -7.4332e-02, 9.3812e-02),
    8: (0.0, -8.6317e-02, 7.5448e-04, 2.6976e-02, 3.3026e-03, -8.8617e-04, -4.9102e-03, -1.9463e-02),
    9: (2.4237, -1.0084e-01, 5.0099e-02, 1.5808e-02, 3.3125e-03, 5.7194e-03, 2.9735e-03, -1.7235e-03),
    10: (-4.3096, -8.4593e-02, 8.7875e-03, 2.5107e-03, -3.1963e-03, -2.891e-03, -7.3866e-04, 1.2951e-03),
    11: (-3.3169, 1.2634e-02, -2.5619e-02, 2.9446e-04, 9.0815e-04, 2.2207e-04, 7.6032e-05, -4.0082e-05),
    12: (-12.08, -1.0222e-01, 1.6139e-02, 1.4487e-04, -3.8807e-05, 1.4411e-05, -2.3725e-06, -5.5884e-07),
    13: (-5.4917, -4.3703e-02, 8.4361e-03, -1.2007e-03, 5.6302e-05, -2.839e-06, 3.2896e-07, 4.1113e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10816768B2/embodiment-2")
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
