"""US11314058B2/embodiment-1: miniature camera lens, 6 elements, 3.553 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.553 / 1.87
HALF_FIELD = 39.305

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.282, None),  # 1: stop
    (1.657, 0.489, (1.5457, 55.95)),
    (1.631, 0.069, None),
    (1.56, 0.232, (1.6672, 20.41)),
    (1.467, 0.136, None),  # 5
    (3.634, 0.407, (1.5457, 55.95)),
    (3.489, 0.025, None),
    (2.909, 0.377, (1.5456, 56.03)),
    (-63.72, 0.456, None),
    (3.078, 0.524, (1.5457, 55.95)),  # 10
    (-12.176, 0.682, None),
    (6.922, 0.465, (1.5456, 56.03)),
    (1.659, 0.351, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.312, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.65777, -3.1163e-02, 4.1778e-02, -1.4869e-01, 2.8627e-01, -3.1025e-01, 1.6729e-01, -2.8314e-02),
    3: (-14.551, -8.7066e-02, 2.1805e-01, -3.1194e-01, 3.8168e-01, -2.1679e-01, -2.1329e-02, 1.0234e-01),
    4: (-4.2516, -4.2322e-01, 5.2508e-01, -2.7281e-01, -5.5592e-03, 6.4379e-02, -1.345e-01, 1.0846e-01),
    5: (-1.0158, -2.0331e-01, 3.1026e-01, -4.5101e-01, 1.256e+00, -2.306e+00, 2.0197e+00, -6.7176e-01),
    6: (10.189, -3.0656e-02, -3.2853e-02, 1.2792e-01, -8.1083e-01, 1.5439e+00, -1.2725e+00, 4.5846e-01),
    7: (-63.061, -3.4783e-01, -1.2183e-01, 1.4442e+00, -2.6756e+00, 2.3574e+00, -1.0668e+00, 2.6153e-01),
    8: (2.7757, -6.5736e-01, 4.1641e-01, 1.3001e-01, 4.423e-01, -1.7298e+00, 1.6406e+00, -5.0113e-01),
    9: (2758.0, -2.6196e-01, 5.6274e-02, 2.9689e-01, -4.0048e-01, 2.015e-01, -4.5741e-02, 4.284e-03),
    10: (-46.509, -1.2017e-02, -1.4904e-01, -6.0029e-02, 3.35e-01, -3.1814e-01, 1.3244e-01, -2.0896e-02),
    11: (-64.766, -7.3885e-02, -1.4112e-02, -8.6332e-02, 1.4575e-01, -7.5562e-02, 1.6448e-02, -1.1582e-03),
    12: (-2273.1, -2.9786e-01, 1.2857e-01, 2.0098e-03, -1.4703e-02, 4.106e-03, -4.2743e-04, 1.1809e-05),
    13: (-15.501, -1.585e-01, 1.1763e-01, -5.0428e-02, 1.382e-02, -2.3866e-03, 2.3498e-04, -9.965e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314058B2/embodiment-1")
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
