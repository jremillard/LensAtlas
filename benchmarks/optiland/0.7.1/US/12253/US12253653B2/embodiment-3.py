"""US12253653B2/embodiment-3: wide-angle lens, 4 elements, 1.84 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.84 / 2.2
HALF_FIELD = 49.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.722, None),  # 1: stop
    (3.001, 0.55, (1.67, 19.39)),
    (1.686, 0.158, None),
    (5.705, 1.397, (1.5444, 55.82)),
    (5.161, 0.044, None),  # 5
    (1.263, 1.151, (1.5444, 55.82)),
    (-1.059, 0.071, None),
    (3.171, 0.661, (1.67, 19.39)),
    (0.928, 0.443, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-29.756, 3.2859e-01, 4.227e-01, -6.2732e+00, 3.1122e+01, -8.6912e+01, 1.4848e+02, -1.532e+02, 8.7234e+01, -2.0873e+01),
    3: (-17.701, 1.1276e+00, -3.0322e+00, 5.6117e+01, -6.9836e+02, 5.5819e+03, -2.7353e+04, 8.0421e+04, -1.2817e+05, 8.352e+04),
    4: (50.121, 3.2249e-01, -5.4361e+00, 1.4158e+02, -2.0991e+03, 1.9311e+04, -1.1061e+05, 3.8147e+05, -7.2097e+05, 5.6806e+05),
    5: (-150.25, 3.5648e-01, -4.994e+00, 1.7077e+01, -3.723e+01, 5.4706e+01, -5.3688e+01, 3.3821e+01, -1.2447e+01, 2.0657e+00),
    6: (-1.4712, 3.251e-01, -3.0089e+00, 9.6885e+00, -1.9412e+01, 2.5183e+01, -2.1121e+01, 1.1042e+01, -3.2658e+00, 4.1654e-01),
    7: (-4.0245, 4.6524e-01, -1.5681e+00, 3.5641e+00, -6.1208e+00, 6.983e+00, -5.0569e+00, 2.2337e+00, -5.4892e-01, 5.7572e-02),
    8: (-3.0398, 5.1895e-02, -1.231e+00, 1.988e+00, -2.4328e+00, 2.3384e+00, -1.507e+00, 5.8756e-01, -1.2391e-01, 1.0784e-02),
    9: (-5.4918, -1.0548e-01, -2.22e-01, 4.177e-01, -3.6324e-01, 1.896e-01, -6.1794e-02, 1.2318e-02, -1.3763e-03, 6.6134e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12253653B2/embodiment-3")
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
