"""US10288847B1/embodiment-3: miniature camera lens, 6 elements, 3.822 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.822 / 2.1
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (1.9346, 0.23, (1.9229, 18.9)),
    (1.4537, 0.044, None),
    (1.4925, 0.624, (1.5445, 55.99)),
    (-11.5844, 0.37, None),  # 5
    (18.4909, 0.23, (1.6713, 19.24)),
    (7.8351, 0.454, None),
    (-1.0939, 0.315, (1.5449, 55.93)),
    (-1.2349, 0.03, None),
    (2.9004, 0.781, (1.5352, 56.09)),  # 10
    (-5.1846, 0.444, None),
    (-2.816, 0.4, (1.5352, 56.09)),
    (2.5144, 0.202, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.4317, -2.1568e-03, -2.2487e-02, -4.4114e-02, -8.2482e-02, 2.214e-01, -1.8496e-01, 5.2846e-02),
    3: (-7.9935, 1.0541e-02, 3.8895e-02, -3.1476e-01, 3.8313e-01, -2.9922e-01, 1.8179e-01, -6.0455e-02),
    4: (-9.5364, 1.1053e-01, 2.3242e-02, -1.1153e-01, 1.1771e-01, -6.2656e-02, 3.2329e-02, -5.7502e-03),
    5: (119.5, -6.521e-02, 4.6753e-02, 8.2532e-03, -4.2321e-02, 2.6531e-01, -3.8344e-01, 1.896e-01),
    6: (19.324, -2.7531e-01, -5.0918e-02, 1.0936e-01, -2.8999e-02, 5.6677e-02, 4.1862e-02, -4.3082e-02),
    7: (-19.4, -1.8992e-01, -2.4782e-02, 3.2929e-02, 3.4673e-02, -2.8187e-03, -6.9682e-03, 1.4478e-02),
    8: (-0.40486, 3.3662e-01, -2.1459e-01, 4.402e-02, 1.5147e-02, 8.7558e-03, -6.8142e-03, 2.6365e-03),
    9: (-3.021, -2.3901e-03, -4.8814e-03, 9.9452e-03, -2.034e-04, 4.4852e-04, 9.9325e-04, -1.0699e-03),
    10: (-0.017959, -9.1141e-02, 3.063e-02, -1.2511e-02, 2.3339e-03, -5.9258e-05, -9.9044e-07, -1.2949e-05),
    11: (4.7441, 5.0483e-03, -2.2662e-02, 3.7486e-03, 2.6499e-04, 1.5468e-05, 7.8553e-06, 5.2725e-06),
    12: (0.049631, -7.9252e-02, 1.2008e-02, 1.1251e-03, -3.8561e-05, 5.1699e-05, 6.3251e-06, -4.4757e-07),
    13: (-14.721, -5.2403e-02, 1.404e-02, -1.8157e-03, 4.4905e-05, 1.439e-06, 1.4638e-06, -1.6554e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10288847B1/embodiment-3")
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
