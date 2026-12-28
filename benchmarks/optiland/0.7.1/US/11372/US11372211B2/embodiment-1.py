"""US11372211B2/embodiment-1: miniature camera lens, 6 elements, 4.38 mm, f/2.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.38 / 2.13
HALF_FIELD = 33.185

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.401, None),  # 1: stop
    (2.044, 0.5, (1.5457, 55.95)),
    (2.26, 0.07, None),
    (1.478, 0.343, (1.6664, 20.4)),
    (1.112, 0.13, None),  # 5
    (2.222, 0.198, (1.5457, 55.95)),
    (2.107, 0.012, None),
    (1.69, 0.29, (1.6664, 20.4)),
    (2.199, 0.492, None),
    (5.875, 0.776, (1.5457, 55.95)),  # 10
    (-1.803, 0.908, None),
    (-4.055, 0.231, (1.5137, 56.26)),
    (3.988, 0.35, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.984, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.8553, -4.0919e-02, 8.2224e-02, -2.0296e-01, 3.2292e-01, -3.0621e-01, 1.5968e-01, -3.6393e-02),
    3: (-40.696, -1.7137e-02, 2.2786e-01, -2.6546e-01, 3.8852e-01, -2.588e-01, -4.5933e-02, 9.5352e-02),
    4: (-0.92879, -4.0129e-01, 5.8886e-01, -3.4072e-01, 5.4765e-02, -9.9738e-02, 1.1291e-01, -3.7583e-02),
    5: (-0.55709, -2.5621e-01, 2.868e-01, -4.1736e-01, 1.4363e+00, -2.6447e+00, 2.1936e+00, -7.0821e-01),
    6: (2.0543, -4.7958e-03, -2.0512e-01, 3.5709e-01, -7.8279e-01, 1.6299e+00, -1.3322e+00, 3.2777e-01),
    7: (1.8868, -3.0466e-01, -1.7103e-01, 1.4035e+00, -2.4573e+00, 2.4406e+00, -1.2307e+00, 2.1142e-01),
    8: (1.2213, -4.2983e-01, 1.7772e-01, 1.9824e-01, 4.4402e-01, -1.7726e+00, 1.7475e+00, -5.8344e-01),
    9: (1.633, -8.3558e-02, -1.4448e-01, 4.5618e-01, -5.1499e-01, 2.0004e-01, 1.6242e-02, -8.2716e-03),
    10: (-576.43, 1.0435e-01, -1.1371e-01, -1.814e-02, 2.6275e-01, -3.47e-01, 2.0015e-01, -4.4822e-02),
    11: (-2.6812, -6.6303e-02, 2.0919e-02, -6.6118e-02, 1.3339e-01, -1.369e-01, 7.1028e-02, -1.5056e-02),
    12: (3.3589, -2.6068e-01, 1.2358e-01, -8.8994e-03, -1.5644e-02, 4.7195e-03, -1.9992e-03, 5.0509e-04),
    13: (-51.777, -1.7512e-01, 1.2016e-01, -5.0326e-02, 1.3919e-02, -2.5939e-03, 3.135e-04, -2.3046e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372211B2/embodiment-1")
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
