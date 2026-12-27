"""US11782245B2/embodiment-3: miniature camera lens, 5 elements, 3.798 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.798 / 1.65
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.516, None),  # 1: stop
    (1.496, 0.719, (1.497, 81.6)),
    (4.778, 0.173, None),
    (3.7, 0.22, (1.67, 19.39)),
    (2.851, 0.408, None),  # 5
    (-18.695, 0.496, (1.5444, 55.82)),
    (-15.894, 0.35, None),
    (11.614, 0.518, (1.5444, 55.82)),
    (-2.339, 0.422, None),
    (6.652, 0.344, (1.5438, 56.03)),  # 10
    (1.126, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.431, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.065828, -1.452e-02, 8.0835e-02, -3.627e-01, 9.8185e-01, -1.6714e+00, 1.7971e+00, -1.1888e+00, 4.4208e-01, -7.1159e-02),
    3: (-31.79, -1.3226e-02, -8.7749e-02, 4.9908e-01, -1.5162e+00, 2.8401e+00, -3.3334e+00, 2.377e+00, -9.4053e-01, 1.578e-01),
    4: (2.9163, -1.4185e-01, 1.1877e-01, -4.181e-01, 1.7955e+00, -4.2373e+00, 6.0291e+00, -5.1939e+00, 2.5036e+00, -5.1857e-01),
    5: (5.6403, -1.103e-01, 6.0684e-02, -1.3255e-01, 8.2116e-01, -2.2705e+00, 3.8249e+00, -4.0126e+00, 2.3817e+00, -5.9053e-01),
    6: (-98.897, -9.3058e-02, -3.4349e-01, 2.4578e+00, -1.0851e+01, 2.8849e+01, -4.724e+01, 4.6361e+01, -2.4999e+01, 5.6952e+00),
    7: (-97.467, -1.0324e-01, -7.1821e-02, 8.0971e-02, 5.4062e-02, -4.4563e-01, 7.3044e-01, -5.8076e-01, 2.3118e-01, -3.636e-02),
    8: (50.79, -1.7037e-02, -1.0946e-01, 1.2179e-01, -1.1811e-01, 8.1085e-02, -4.0993e-02, 1.3193e-02, -1.8932e-03, 3.3734e-05),
    9: (-3.0567, -4.6045e-02, 1.814e-02, -3.8534e-02, 6.4101e-02, -4.4552e-02, 1.6415e-02, -3.4479e-03, 3.9835e-04, -2.0163e-05),
    10: (-400.0, -5.941e-01, 4.821e-01, -2.0148e-01, 5.266e-02, -9.0639e-03, 1.032e-03, -7.5502e-05, 3.2841e-06, -6.743e-08),
    11: (-8.7072, -2.2914e-01, 1.7435e-01, -8.2256e-02, 2.628e-02, -5.8814e-03, 9.0293e-04, -8.9712e-05, 5.1639e-06, -1.3043e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11782245B2/embodiment-3")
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
