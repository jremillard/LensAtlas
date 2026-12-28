"""US11774726B2/embodiment-2: miniature camera lens, 6 elements, 7.891 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.891 / 2
HALF_FIELD = 23.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.127, None),  # 1: stop
    (2.084, 1.491, (1.456, 89.6)),
    (-60.23, 0.291, None),
    (15.381, 0.35, (1.5661, 37.71)),
    (8.11, 0.384, None),  # 5
    (-4.75, 0.35, (1.6153, 25.94)),
    (15.752, 0.232, None),
    (5.224, 0.35, (1.67, 19.39)),
    (14.453, 1.058, None),
    (16.981, 0.516, (1.5444, 55.82)),  # 10
    (4.415, 0.61, None),
    (-29.803, 0.768, (1.6701, 19.39)),
    (500.0, 0.25, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.631, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.10887, -1.288e-03, -1.1845e-03, 1.2073e-03, -1.0278e-03, 4.4037e-04, -1.0488e-04, 8.9514e-06, 6.9591e-07, -1.6593e-07),
    3: (99.0, 6.1832e-03, 4.2045e-04, -1.544e-03, 6.3924e-04, -1.3303e-04, 1.587e-05, -1.0867e-06, 3.9463e-08, -5.8696e-10),
    4: (84.037, 1.0405e-03, 1.4144e-02, -1.3358e-02, 7.6384e-03, -2.1581e-03, 1.2834e-04, 1.557e-04, -4.8272e-05, 4.276e-06),
    5: (-4.9811, -5.3231e-03, 2.8197e-02, -1.983e-02, 8.6601e-03, -5.3161e-03, 7.8896e-03, -6.8862e-03, 2.9598e-03, -5.0609e-04),
    6: (7.5474, 3.6571e-05, 8.5911e-02, -1.1804e-01, 9.8614e-02, -5.7119e-02, 2.3499e-02, -6.3091e-03, 9.3501e-04, -5.5658e-05),
    7: (-99.0, -6.7009e-02, 1.7197e-01, -2.444e-01, 2.4854e-01, -1.9897e-01, 1.1579e-01, -4.4123e-02, 9.4206e-03, -8.3144e-04),
    8: (6.8198, -1.4053e-01, 7.8331e-02, -5.4199e-02, -2.54e-02, 7.8942e-02, -8.5239e-02, 5.1813e-02, -1.7825e-02, 2.6908e-03),
    9: (-20.122, -7.0364e-02, 1.3991e-02, 2.0274e-02, -5.8424e-02, 6.243e-02, -3.8754e-02, 1.4375e-02, -2.827e-03, 2.2226e-04),
    10: (78.235, -8.9104e-02, 1.4776e-02, -4.3026e-03, 1.1123e-03, -3.6503e-04, 8.7628e-05, -1.0912e-05, 6.5478e-07, -1.5202e-08),
    11: (2.3601, -8.1733e-02, 2.0405e-02, -8.399e-03, 2.7542e-03, -7.401e-04, 1.445e-04, -1.8221e-05, 1.2716e-06, -3.625e-08),
    12: (-99.0, -2.3846e-02, 7.3174e-03, -2.8957e-03, 5.2104e-04, -4.4641e-05, 2.0502e-06, -5.225e-08, 6.9966e-10, -3.855e-12),
    13: (99.0, -3.0181e-02, 6.9287e-03, -2.0223e-03, 4.1934e-04, -6.3188e-05, 7.1077e-06, -5.7312e-07, 2.8927e-08, -6.5194e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11774726B2/embodiment-2")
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
