"""US11163140B2/embodiment-1: miniature camera lens, 7 elements, 6.306 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.306 / 1.9
HALF_FIELD = 31.835

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.724, 0.6, (1.5439, 55.95)),
    (5.205, 0.05, None),
    (3.421, 0.37, (1.5672, 37.49)),
    (3.614, 0.158, None),  # 5
    (6.419, 0.23, (1.6713, 19.24)),
    (3.517, 0.089, None),
    (3.107, 1.364, (1.5439, 55.95)),
    (52.103, 0.421, None),
    (-9.037, 1.092, (1.7174, 29.5)),  # 10
    (-14.526, 0.216, None),
    (6.095, 1.427, (1.5672, 37.49)),
    (3.518, 0.505, None),
    (-3.747, 0.39, (1.7174, 29.5)),
    (-4.581, 0.001, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.8333e-03, -3.3686e-03, -1.0561e-03, -6.1449e-04, -1.5254e-05, 7.173e-05, -7.7727e-06),
    3: (0.0, -3.0309e-02, -4.4526e-03, 1.0657e-03, -5.5702e-04, 5.8174e-04, -2.4912e-04, 3.4797e-05),
    4: (0.0, -2.5314e-02, -1.7485e-04, 2.8825e-03, 1.2274e-03, -4.5085e-04, -4.7176e-05, 1.6376e-05),
    5: (0.0, -9.7838e-03, -4.4275e-03, 5.2318e-04, 1.5607e-04, -2.6624e-05, 2.9119e-05, -7.137e-06),
    6: (0.0, 1.5017e-02, -2.8053e-02, 1.2106e-02, -4.5761e-03, 1.9704e-03, -4.5069e-04, 3.8257e-05),
    7: (0.0, 1.8615e-02, -5.395e-02, 4.063e-02, -1.8667e-02, 6.0913e-03, -1.0319e-03, 3.6588e-05),
    8: (0.0, -7.8036e-03, -2.2773e-02, 8.7356e-03, 5.4452e-03, -6.6983e-03, 2.6938e-03, -4.0777e-04),
    9: (0.0, -3.1827e-03, -6.8803e-03, 5.7611e-03, -8.5655e-03, 4.8102e-03, -1.1556e-03, 9.485e-05),
    10: (0.0, -1.5095e-02, 1.9503e-02, -3.275e-02, 2.5891e-02, -1.4583e-02, 4.5977e-03, -6.016e-04),
    11: (0.0, -8.5942e-02, 7.6455e-02, -4.0675e-02, 1.2893e-02, -2.6484e-03, 3.4413e-04, -2.087e-05),
    12: (0.62908, -1.6202e-01, 9.783e-02, -4.4861e-02, 1.3631e-02, -2.9759e-03, 4.2938e-04, -2.7856e-05),
    13: (0.0, -6.752e-02, 2.3896e-02, -6.2552e-03, 1.0771e-03, -1.1505e-04, 6.6954e-06, -1.6097e-07),
    14: (0.0, 4.9411e-02, -1.5864e-02, 3.8813e-03, -5.4134e-04, 4.1064e-05, -1.5841e-06, 2.4519e-08),
    15: (0.0, 5.7728e-02, -1.9428e-02, 3.8798e-03, -4.5789e-04, 3.1884e-05, -1.2237e-06, 2.0063e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11163140B2/embodiment-1")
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
