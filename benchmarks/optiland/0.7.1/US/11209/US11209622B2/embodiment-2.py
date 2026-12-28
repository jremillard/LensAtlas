"""US11209622B2/embodiment-2: miniature camera lens, 6 elements, 3.938 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.938 / 2.03
HALF_FIELD = 39.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.08, None),  # 1: stop
    (2.146, 0.22, (1.6713, 19.24)),
    (2.444, 0.03, None),
    (3.359, 0.659, (1.5449, 55.93)),
    (-4.425, 0.178, None),  # 5
    (91.209, 0.22, (1.6713, 19.24)),
    (3.069, 0.376, None),
    (3.611, 0.446, (1.651, 21.51)),
    (4.651, 0.405, None),
    (-31.022, 0.569, (1.5449, 55.93)),  # 10
    (-1.303, 0.387, None),
    (-4.223, 0.39, (1.5449, 55.93)),
    (1.613, 0.793, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.6803, -2.6951e-02, -3.7422e-02, -4.0623e-04, -1.2184e-02, -6.3043e-03, 2.9663e-02, -1.3342e-02),
    3: (-3.6353, -3.2509e-02, -1.2893e-02, -6.9526e-03, -2.046e-03, 5.8074e-03, 4.3216e-03, -3.8028e-03),
    4: (0.95557, -3.7225e-03, 2.7356e-02, -1.3393e-03, -3.7774e-05, -5.1447e-03, -3.1423e-03, 2.2642e-03),
    5: (-0.48546, 3.727e-03, -3.0227e-02, 9.6775e-03, 3.2659e-03, -6.5895e-04, -1.3184e-03, 3.009e-04),
    6: (0.0, -4.2799e-02, -3.9504e-03, 1.0162e-02, 6.6486e-03, 1.4313e-03, -5.6444e-04, -3.2063e-04),
    7: (-11.429, -8.8635e-03, 6.1782e-03, 1.1901e-02, -6.2969e-04, -1.0922e-03, 5.5975e-04, 1.1134e-03),
    8: (0.0, -4.8301e-02, 1.125e-02, 4.286e-04, -6.0535e-04, -2.4172e-04, -6.1824e-05, 8.1242e-07),
    9: (0.0, -5.0749e-02, 8.3723e-04, 1.2495e-03, 2.3337e-04, -1.239e-04, -4.3314e-05, -4.991e-06),
    10: (0.0, -3.2543e-02, -4.4161e-03, -1.3761e-03, -7.0387e-04, -7.8099e-05, 3.2553e-05, 4.2053e-05),
    11: (-3.9688, -2.381e-02, 1.0084e-02, 9.7332e-04, -1.0045e-04, -2.7217e-05, -6.0503e-06, 1.61e-07),
    12: (0.0, -1.6721e-02, 2.6269e-03, 2.2638e-04, 2.0314e-05, -7.333e-07, -4.5461e-07, -7.423e-08),
    13: (-9.6693, -2.6453e-02, 2.9408e-03, -3.187e-04, -6.4854e-06, 9.7667e-07, 1.2538e-07, -4.4079e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209622B2/embodiment-2")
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
