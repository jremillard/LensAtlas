"""US11460663B2/embodiment-3: miniature camera lens, 6 elements, 3.23 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.23 / 2.1
HALF_FIELD = 44.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.075, None),  # 1: stop
    (2.61, 0.22, (1.5445, 55.99)),
    (3.918, 0.03, None),
    (2.018, 0.392, (1.5445, 55.99)),
    (7.597, 0.2, None),  # 5
    (-10.325, 0.22, (1.6613, 20.37)),
    (-9.828, 0.296, None),
    (-2.796, 0.44, (1.5352, 56.09)),
    (-1.792, 0.172, None),
    (-0.818, 0.281, (1.6713, 19.24)),  # 10
    (-1.268, 0.05, None),
    (1.145, 0.897, (1.5352, 56.09)),
    (1.198, 0.946, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.6672, -1.1301e-02, 1.3049e-01, 1.0129e-01, -1.0014e+00, -8.9338e-01, 6.4544e+00, -5.8529e+00),
    3: (24.348, 3.456e-01, -1.5977e-01, -9.3044e-01, 2.2731e-03, 1.9586e+00, 4.2793e+00, -1.2921e+01),
    4: (5.8694, 2.6697e-01, -4.4323e-01, -9.2732e-01, 3.436e-01, 2.122e+00, 1.5145e+00, -1.4211e+01),
    5: (55.863, -1.3305e-01, -3.2608e-01, 8.7853e-02, 1.8028e-01, -5.1763e-01, -3.9332e+00, 6.3563e+00),
    6: (175.64, -1.3083e-01, -1.2624e-01, -3.5819e-02, 2.7242e-01, 6.8033e-01, 2.1395e+00, -1.9506e+00),
    7: (-96.672, -5.4987e-02, -8.1534e-02, 1.8118e-01, 2.7275e-01, -2.899e-01, 2.6904e-01, 6.152e-01),
    8: (-3.7952, -1.2608e-01, 9.0478e-02, -5.055e-02, -6.0657e-02, 3.5614e-02, 1.6061e-01, -2.1969e-01),
    9: (1.3053, -9.7155e-02, 7.3838e-02, 1.904e-02, -5.8416e-03, -2.0158e-03, -5.4307e-03, 4.8665e-03),
    10: (-5.8522, -8.2729e-02, -4.0506e-02, -2.7565e-03, -3.1147e-03, -1.1415e-02, -6.9225e-03, -3.8293e-03),
    11: (-5.12, 9.4511e-03, -3.2753e-02, -2.1688e-03, 1.3061e-03, 1.0742e-03, 3.6251e-04, -5.5945e-05),
    12: (-8.4295, -7.4664e-02, 1.115e-02, 1.3363e-04, -4.5552e-05, -5.0275e-06, -2.0163e-06, 3.2861e-07),
    13: (-4.7535, -4.2799e-02, 7.5426e-03, -1.0492e-03, 5.0281e-05, -1.066e-07, -4.318e-08, 1.0652e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460663B2/embodiment-3")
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
