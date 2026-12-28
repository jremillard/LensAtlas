"""US10606037B2/embodiment-1: miniature camera lens, 6 elements, 4.134 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.134 / 2.2
HALF_FIELD = 43.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.166, None),  # 1: stop
    (1.967, 0.458, (1.5449, 55.93)),
    (6.567, 0.04, None),
    (4.802, 0.215, (1.6613, 20.37)),
    (3.859, 0.427, None),  # 5
    (-4.602, 0.21, (1.9229, 18.9)),
    (-10.868, 0.113, None),
    (6.356, 0.395, (1.7292, 54.68)),
    (-78.125, 0.719, None),
    (12.294, 0.66, (1.5352, 56.09)),  # 10
    (-2.231, 0.863, None),
    (-1.621, 0.25, (1.5352, 56.09)),
    (6.652, 0.14, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0085933, 2.4454e-03, -6.6744e-03, -5.0422e-04, -1.4573e-03, -1.1957e-02, 2.1313e-03, -6.9335e-04),
    3: (2.5695, -4.8708e-02, -1.9391e-03, 1.3318e-02, -1.7873e-02, -6.7361e-03, -1.9936e-03, 5.9342e-03),
    4: (-16.313, -2.3774e-02, 8.6708e-03, 2.0574e-02, 9.9206e-03, -4.7213e-03, -3.1646e-03, 2.1335e-03),
    5: (0.0, -6.6995e-03, 2.3559e-03, 1.6269e-02, 2.5684e-03, 7.7036e-03, 6.921e-03, -3.7232e-03),
    6: (12.113, -3.3603e-02, -1.0471e-02, -1.4681e-03, 1.3297e-04, -7.4453e-04, 4.2518e-03, 7.375e-03),
    7: (74.766, -5.9248e-02, 3.0523e-02, 1.5245e-03, -9.2257e-03, 8.2784e-03, -3.1199e-03, 1.4198e-03),
    8: (1.3579, -1.0027e-01, 4.3662e-02, -2.6246e-03, -1.1139e-03, 2.7489e-04, 1.2905e-04, -2.8674e-05),
    9: (0.0, -6.8882e-02, 7.6874e-03, -1.0356e-03, 3.0016e-03, -3.0303e-04, 2.3665e-04, -2.1874e-05),
    10: (11.857, -3.007e-02, 6.5642e-03, -3.7357e-03, 3.2671e-04, 1.4425e-05, -7.5773e-07, 4.5102e-08),
    11: (-0.3534, 2.32e-02, 4.9369e-03, -1.6764e-03, 2.7625e-04, -5.5343e-06, -1.2401e-06, -1.6992e-07),
    12: (-2.9614, -3.928e-02, 7.5575e-03, 1.0595e-04, -6.2392e-05, -5.6716e-06, 1.3016e-06, -5.6259e-08),
    13: (3.459, -2.9626e-02, 2.9995e-03, -2.2977e-04, 9.1704e-06, -4.7844e-06, 7.8472e-07, -4.1126e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10606037B2/embodiment-1")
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
