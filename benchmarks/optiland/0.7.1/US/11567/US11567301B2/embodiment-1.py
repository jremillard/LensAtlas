"""US11567301B2/embodiment-1: miniature camera lens, 7 elements, 5.209 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.209 / 1.58
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.727, None),  # 1: stop
    (2.125, 1.009, (1.5264, 76.86)),
    (6.215, 0.145, None),
    (7.57, 0.23, (1.67, 19.39)),
    (5.631, 0.347, None),  # 5
    (9.77, 0.23, (1.67, 19.39)),
    (7.215, 0.157, None),
    (28.53, 0.539, (1.5444, 55.82)),
    (71.198, 0.318, None),
    (3.979, 0.324, (1.5661, 37.71)),  # 10
    (3.865, 0.333, None),
    (2.947, 0.48, (1.5444, 55.82)),
    (-69.27, 0.65, None),
    (-5.982, 0.447, (1.5346, 55.7)),
    (2.937, 0.264, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.54148, 4.936e-03, 4.7352e-03, -4.4778e-03, 3.3761e-03, -1.4645e-03, 3.5209e-04, -4.276e-05),
    3: (-14.498, -1.7585e-02, 9.0178e-03, -5.1421e-03, 4.099e-03, -2.846e-03, 1.031e-03, -1.4456e-04),
    4: (9.4848, -4.6129e-02, 2.8219e-02, 5.0574e-03, -1.4828e-02, 9.8385e-03, -3.0926e-03, 4.5338e-04),
    5: (14.345, -3.8643e-02, 2.7284e-02, -1.5023e-03, -7.1743e-03, 3.4115e-03, -6.1883e-04, 4.087e-05),
    6: (-90.427, -4.7646e-02, 1.6333e-02, -3.5968e-02, 4.418e-02, -3.5448e-02, 1.4468e-02, -2.1815e-03),
    7: (-26.401, -5.1809e-02, 3.5728e-02, -6.2935e-02, 7.2273e-02, -4.9672e-02, 1.7778e-02, -2.3397e-03),
    8: (98.835, -4.3203e-02, 3.0733e-02, -5.5966e-02, 5.9921e-02, -3.6798e-02, 1.1258e-02, -1.2604e-03),
    9: (99.0, -6.1379e-02, 3.7865e-02, -4.2048e-02, 2.6824e-02, -1.0133e-02, 1.9712e-03, -1.4943e-04),
    10: (-7.8047, -1.1259e-01, 9.7596e-02, -6.8693e-02, 2.7471e-02, -6.4497e-03, 7.6665e-04, -3.1635e-05),
    11: (-7.6416, -1.5006e-01, 9.5724e-02, -4.7374e-02, 1.3722e-02, -2.0986e-03, 1.5313e-04, -3.9087e-06),
    12: (-4.4994, -1.973e-02, -1.9904e-02, 1.1572e-02, -4.5351e-03, 9.0873e-04, -8.4098e-05, 2.91e-06),
    13: (-45.828, 4.7071e-02, -4.9437e-02, 2.1369e-02, -5.939e-03, 9.7491e-04, -8.3553e-05, 2.8581e-06),
    14: (-0.39521, -1.3254e-01, 4.5683e-02, -7.1497e-03, 6.2945e-04, -3.1725e-05, 8.4897e-07, -9.3006e-09),
    15: (-13.792, -7.9124e-02, 2.8272e-02, -6.2786e-03, 8.5841e-04, -7.114e-05, 3.2379e-06, -6.1227e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567301B2/embodiment-1")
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
