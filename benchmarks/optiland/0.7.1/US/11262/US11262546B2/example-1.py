"""US11262546B2/example-1: miniature camera lens, 7 elements, 4.29 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.29 / 1.68
HALF_FIELD = 39.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.57, None),  # 1: stop
    (1.7722, 0.7075, (1.544, 55.57)),
    (4.4891, 0.1507, None),
    (3.5194, 0.22, (1.671, 19.24)),
    (2.9991, 0.1452, None),  # 5
    (INF, 0.1585, None),
    (17.9963, 0.4663, (1.544, 55.57)),
    (-3.3723, 0.0366, None),
    (-3.6699, 0.3141, (1.671, 19.24)),
    (-30.6966, 0.3371, None),  # 10
    (12.3026, 0.3297, (1.671, 19.24)),
    (2.5131, 0.0965, None),
    (2.5264, 0.502, (1.639, 23.52)),
    (-2.0546, 0.3514, None),
    (-2.4118, 0.3349, (1.607, 28.92)),  # 15
    (2.6446, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.6595094, 1.886365e-02, -9.818221e-05, 9.844447e-03, -7.149263e-03, 4.28971e-03, -8.970178e-04, 0.0),
    3: (11.49482, -7.19631e-02, 4.915023e-02, -6.505936e-02, 6.075169e-02, -3.382574e-02, 6.19515e-03, 0.0),
    4: (7.049543, -1.600507e-01, 4.213952e-02, 9.230484e-04, 2.037773e-02, -3.866724e-02, 1.469867e-02, 0.0),
    5: (-23.42974, -3.217768e-03, -4.041426e-02, 1.239636e-02, 1.269593e-01, -1.637783e-01, 6.363609e-02, 0.0),
    7: (-17.19363, -1.911947e-02, -4.515265e-02, 4.462317e-02, -8.508071e-02, 6.795477e-02, -3.740079e-02, 0.0),
    8: (6.229244, 2.048442e-01, -5.555174e-01, 8.004692e-01, -8.427267e-01, 5.076751e-01, -1.235538e-01, 0.0),
    9: (4.33419, 1.608275e-01, -5.693229e-01, 8.766533e-01, -9.40874e-01, 5.984788e-01, -1.635676e-01, 8.038193e-03),
    10: (0.0, -4.587295e-02, -1.081941e-02, -5.761718e-02, 1.031132e-01, -7.423358e-02, 2.320915e-02, -1.806116e-03),
    11: (-5.214826, -2.329669e-01, 2.715081e-01, -2.261598e-01, 2.19149e-02, 8.265038e-02, -5.042962e-02, 8.940907e-03),
    12: (-3.099051, -4.523061e-01, 4.412235e-01, -4.164109e-01, 2.509824e-01, -8.251939e-02, 1.391058e-02, -9.598113e-04),
    13: (0.5275, -1.814049e-01, 1.375461e-01, -1.36715e-01, 5.445127e-02, -9.048004e-03, 5.789819e-04, -1.375846e-05),
    14: (-16.50175, 3.929722e-03, 1.188054e-01, -1.377096e-01, 6.24084e-02, -1.418897e-02, 1.604373e-03, -7.121971e-05),
    15: (-26.54978, -2.48086e-01, 1.388689e-01, -3.198357e-02, 1.71268e-03, 6.011504e-04, -1.104875e-04, 5.609697e-06),
    16: (-4.53817, -1.880773e-01, 1.199882e-01, -5.182617e-02, 1.378677e-02, -2.162956e-03, 1.813461e-04, -6.214102e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262546B2/example-1")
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
