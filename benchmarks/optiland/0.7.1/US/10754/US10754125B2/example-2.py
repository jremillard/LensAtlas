"""US10754125B2/example-2: wide-angle lens, 5 elements, 2.66 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.66 / 1.8
HALF_FIELD = 49.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.051, None),  # 1: stop
    (2.2559, 0.3923, (1.544, 55.86)),
    (6.3436, 0.1209, None),
    (9.5, 0.4886, (1.535, 55.66)),
    (-2.5193, 0.3838, None),  # 5
    (-0.7424, 0.2421, (1.661, 20.37)),
    (-1.5132, 0.02, None),
    (12.0245, 0.4556, (1.544, 55.86)),
    (-1.9696, 0.02, None),
    (INF, 0.3635, (1.614, 25.58)),  # 10
    (INF, 0.0451, None),
    (1.0176, 0.5421, (1.535, 55.66)),
    (0.7909, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3742, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.695462, -7.527715e-02, 2.319407e-02, -2.762643e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.220918e-01, -8.729089e-02, -6.155922e-01, 7.070838e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-31.19093, -1.512366e-01, -2.817847e-01, -1.869433e-01, -8.875539e-02, 4.416396e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-0.1335637, -1.504052e-01, 1.138025e-02, -3.627602e-01, -4.029084e-01, 2.133227e+00, -2.637456e+00, 1.077927e+00, 0.0, 0.0),
    6: (-0.9278509, 7.168343e-02, -7.631071e-01, 3.243245e+00, -6.825057e+00, 7.731701e+00, -4.665493e+00, 1.329231e+00, 0.0, 0.0),
    7: (0.0, -8.02963e-02, -3.797023e-01, 2.386234e+00, -4.836478e+00, 5.042076e+00, -2.735304e+00, 6.183892e-01, 0.0, 0.0),
    8: (97.80001, -5.779474e-01, 1.778412e+00, -3.077586e+00, 3.239769e+00, -2.13836e+00, 7.708789e-01, -1.003858e-01, -9.792236e-03, 0.0),
    9: (-3.361475, -1.493699e-01, 7.726362e-01, -1.755397e+00, 2.345984e+00, -1.914744e+00, 9.001788e-01, -2.228034e-01, 2.278357e-02, 0.0),
    10: (0.0, 9.373616e-01, -1.985774e+00, 2.356057e+00, -1.898728e+00, 1.074841e+00, -4.37473e-01, 1.215196e-01, -1.973163e-02, 1.335666e-03),
    11: (0.0, 1.235279e+00, -2.741133e+00, 3.329674e+00, -2.635137e+00, 1.382481e+00, -4.716857e-01, 9.969614e-02, -1.178015e-02, 5.92443e-04),
    12: (-1.804938, -1.996052e-01, -1.225109e-02, -1.069381e-01, 2.13328e-01, -1.392405e-01, 4.556365e-02, -8.139113e-03, 7.604543e-04, -2.917784e-05),
    13: (-4.974734, -2.768815e-02, -9.625771e-02, 9.673744e-02, -4.256441e-02, 1.040494e-02, -1.474588e-03, 1.151275e-04, -4.0771e-06, 2.624107e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10754125B2/example-2")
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
