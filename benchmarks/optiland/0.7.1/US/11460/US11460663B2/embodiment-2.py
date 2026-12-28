"""US11460663B2/embodiment-2: miniature camera lens, 6 elements, 3.301 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.301 / 2.19
HALF_FIELD = 44.285

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.075, None),  # 1: stop
    (2.644, 0.22, (1.5445, 55.99)),
    (3.614, 0.03, None),
    (1.908, 0.403, (1.5445, 55.99)),
    (8.043, 0.202, None),  # 5
    (-6.776, 0.222, (1.6613, 20.37)),
    (-6.346, 0.311, None),
    (-2.675, 0.419, (1.5352, 56.09)),
    (-1.842, 0.16, None),
    (-0.806, 0.287, (1.6713, 19.24)),  # 10
    (-1.242, 0.04, None),
    (1.159, 0.891, (1.5352, 56.09)),
    (1.224, 1.003, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.5867, -1.992e-02, 1.1822e-01, 2.3123e-01, -1.1159e+00, -1.1912e+00, 6.7738e+00, -5.7463e+00),
    3: (20.341, 2.2934e-01, 1.3327e-01, -1.1865e+00, -4.7795e-01, 2.0237e+00, 5.6817e+00, -1.3517e+01),
    4: (4.7461, 1.8991e-01, -2.3878e-01, -9.1108e-01, -1.8917e-01, 1.9827e+00, 2.3682e+00, -1.3201e+01),
    5: (-13.304, -1.1963e-01, -2.778e-01, 2.1891e-02, 2.276e-01, -4.6838e-01, -3.5899e+00, 5.6358e+00),
    6: (22.909, -1.6091e-01, -1.0446e-01, -8.2674e-03, 3.0635e-01, 7.7258e-01, 1.8825e+00, -2.4966e+00),
    7: (16.304, -5.4134e-02, -5.1405e-02, 2.2049e-01, 2.5303e-01, -2.7651e-01, 3.6196e-01, 4.4795e-01),
    8: (-4.5927, -1.318e-01, 6.3361e-02, -3.1459e-02, -4.2879e-02, 3.7995e-02, 1.3293e-01, -2.369e-01),
    9: (1.3567, -8.9978e-02, 6.9474e-02, 1.8392e-02, -6.3342e-03, -9.2374e-04, -5.3016e-03, -2.3357e-03),
    10: (-5.6867, -7.5405e-02, -3.0611e-02, -1.9833e-03, -3.1195e-03, -1.2979e-02, -7.5322e-03, -3.2569e-03),
    11: (-4.9611, 1.3749e-02, -2.8587e-02, -1.6936e-03, 1.1117e-03, 7.5014e-04, 3.0763e-04, -1.7935e-06),
    12: (-8.5466, -7.4321e-02, 1.1177e-02, 1.3784e-04, -4.6137e-05, -5.1999e-06, -2.0217e-06, 3.3464e-07),
    13: (-4.965, -4.2561e-02, 7.3794e-03, -1.0211e-03, 5.1462e-05, -1.5917e-07, -5.2237e-08, 9.4208e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460663B2/embodiment-2")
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
