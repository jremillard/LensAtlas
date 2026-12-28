"""US11480771B2/embodiment-3: miniature camera lens, 6 elements, 5.424 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.424 / 1.9
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.622, None),  # 1: stop
    (1.854, 0.867, (1.545, 55.81)),
    (8.324, 0.133, None),
    (21.115, 0.358, (1.67, 19.39)),
    (4.337, 0.326, None),  # 5
    (11.921, 0.45, (1.5843, 28.25)),
    (54.228, 0.293, None),
    (29.259, 0.32, (1.6153, 25.94)),
    (15.389, 0.483, None),
    (5.44, 0.63, (1.545, 55.81)),  # 10
    (-8.008, 0.5, None),
    (-6.886, 0.48, (1.545, 55.81)),
    (3.044, 0.15, None),
    (INF, 0.21, (1.5168, 64.21)),
    (INF, 0.789, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.4256, -2.0332e-02, 1.2902e-01, -3.3295e-01, 5.378e-01, -5.5145e-01, 3.6017e-01, -1.4525e-01, 3.2973e-02, -3.2357e-03),
    3: (-8.7605, -5.0098e-02, 6.3738e-02, -6.3381e-02, 3.2876e-02, 7.5157e-03, -2.4085e-02, 1.5433e-02, -4.4105e-03, 4.7188e-04),
    4: (57.496, -8.7219e-02, 2.0169e-01, -3.9907e-01, 6.5864e-01, -7.6467e-01, 5.868e-01, -2.8146e-01, 7.6403e-02, -8.9615e-03),
    5: (2.0607, -9.5863e-02, 5.3519e-01, -1.9866e+00, 4.959e+00, -7.8838e+00, 7.9418e+00, -4.9049e+00, 1.695e+00, -2.5076e-01),
    6: (-43.894, -5.385e-02, -3.0476e-02, 2.4039e-01, -6.8912e-01, 1.0569e+00, -9.8059e-01, 5.5141e-01, -1.7572e-01, 2.4903e-02),
    7: (105.59, -9.6974e-02, 1.891e-01, -5.5714e-01, 1.0743e+00, -1.3524e+00, 1.0645e+00, -5.0303e-01, 1.295e-01, -1.3782e-02),
    8: (-123.87, -1.2396e-01, -3.4999e-03, 1.8511e-01, -3.3626e-01, 3.2488e-01, -1.9505e-01, 7.2375e-02, -1.5287e-02, 1.4171e-03),
    9: (43.575, -1.3312e-01, 3.9794e-02, 3.505e-02, -6.0445e-02, 4.3271e-02, -1.7396e-02, 4.0192e-03, -4.9858e-04, 2.5749e-05),
    10: (1.8641, -1.0985e-02, -3.6073e-02, 2.7235e-02, -1.4054e-02, 4.3885e-03, -7.9632e-04, 8.3104e-05, -4.6557e-06, 1.0889e-07),
    11: (-6.6832, 5.9533e-02, -5.3931e-02, 2.81e-02, -1.0809e-02, 2.7551e-03, -4.3433e-04, 4.0543e-05, -2.0525e-06, 4.3411e-08),
    12: (-1.261, -9.5514e-02, 3.4831e-02, -6.5602e-03, 9.1672e-04, -1.0629e-04, 9.5663e-06, -5.8348e-07, 2.0724e-08, -3.2074e-10),
    13: (-18.639, -6.1832e-02, 2.2311e-02, -6.032e-03, 1.1506e-03, -1.4693e-04, 1.1836e-05, -5.6288e-07, 1.4172e-08, -1.4284e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11480771B2/embodiment-3")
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
