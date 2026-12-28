"""US11106016B2/embodiment-3: miniature camera lens, 6 elements, 3.561 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.561 / 2.2
HALF_FIELD = 39.895

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.008, 0.213, (1.661, 20.373)),
    (1.372, 0.041, None),
    (1.531, 0.501, (1.545, 55.987)),
    (13.503, 0.171, None),  # 5
    (2.12, 0.247, (1.545, 55.987)),
    (3.146, 0.487, None),
    (-3.903, 0.335, (1.883, 40.765)),
    (-2.376, 0.426, None),
    (-0.814, 0.225, (1.893, 20.362)),  # 10
    (-1.121, 0.03, None),
    (1.563, 0.905, (1.535, 56.093)),
    (1.363, 0.81, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4887, -1.1712e-01, 3.4676e-02, -6.5435e-02, 1.8138e-03, 1.67e-02, 8.4727e-02, -7.8653e-02),
    3: (-2.4705, -1.4697e-01, 1.8385e-01, -2.729e-01, -1.725e-01, 4.1056e-01, 2.8815e-01, -4.2584e-01),
    4: (1.1183, -1.8138e-01, 1.5016e-01, -2.1481e-01, -1.8893e-01, 1.8335e-01, 4.5713e-01, -3.9139e-01),
    5: (-130.0, -1.923e-01, 1.6539e-01, -1.2519e-01, 1.0054e-01, -2.9863e-02, -1.809e-01, 2.5755e-01),
    6: (-4.0149, -1.914e-01, 1.0916e-02, -9.4035e-02, 1.4254e-01, 3.7105e-02, -2.3353e-01, 1.4438e-01),
    7: (-1.5224, -9.2355e-02, -1.3157e-01, -2.4696e-02, 1.5797e-01, -7.9985e-02, -1.5161e-01, 1.099e-01),
    8: (0.0, -1.293e-01, -2.7023e-03, -7.4334e-02, -3.1521e-02, 4.2823e-02, 5.2856e-02, -1.3906e-02),
    9: (2.8622, -9.5925e-02, 2.573e-02, -5.7978e-03, -2.3543e-02, 1.8788e-02, 1.8082e-02, 2.2683e-03),
    10: (-4.3962, -6.6549e-02, 1.4246e-02, -2.8538e-02, 8.7998e-03, 1.046e-02, -6.8686e-03, -7.6836e-04),
    11: (-4.3781, 1.1836e-02, -2.4185e-02, 5.2495e-03, 5.5835e-04, -2.4865e-04, 1.1171e-04, -2.3745e-05),
    12: (-12.393, -1.2099e-01, 1.8896e-02, 4.7054e-04, 8.7428e-05, -1.8484e-05, -1.8749e-05, 2.4089e-06),
    13: (-5.4989, -5.2877e-02, 1.227e-02, -2.3642e-03, 2.1908e-04, -4.562e-06, -1.4558e-06, 1.066e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11106016B2/embodiment-3")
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
