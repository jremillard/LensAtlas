"""US11460665B2/embodiment-1: miniature camera lens, 7 elements, 6.498 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.498 / 1.9
HALF_FIELD = 31.065

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.644, 0.6, (1.5439, 55.95)),
    (4.738, 0.05, None),
    (3.469, 0.414, (1.5439, 55.95)),
    (3.765, 0.18, None),  # 5
    (6.596, 0.23, (1.7174, 29.5)),
    (3.478, 0.046, None),
    (2.805, 1.166, (1.5439, 55.95)),
    (73.586, 0.624, None),
    (-9.265, 1.295, (1.6713, 19.24)),  # 10
    (-74.421, 0.224, None),
    (7.356, 1.425, (1.7174, 29.5)),
    (4.152, 0.33, None),
    (-3.862, 0.39, (1.615, 25.92)),
    (-4.722, 0.001, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.5738e-03, -3.1247e-03, -1.0222e-03, -5.9943e-04, -9.3871e-06, 7.1259e-05, -7.4083e-06),
    3: (0.0, -2.9911e-02, -4.3247e-03, 1.1905e-03, -5.1137e-04, 5.8409e-04, -2.5213e-04, 3.5131e-05),
    4: (0.0, -2.5138e-02, 2.3444e-04, 2.9837e-03, 1.2484e-03, -4.4559e-04, -4.713e-05, 1.6727e-05),
    5: (0.0, -9.9769e-03, -4.1373e-03, 6.8708e-04, 2.0071e-04, -1.7101e-05, 3.0043e-05, -6.2332e-06),
    6: (0.0, 2.0064e-02, -3.0943e-02, 3.5169e-03, 6.5056e-03, -3.4152e-03, 7.7889e-04, -7.0658e-05),
    7: (0.0, 4.8908e-02, -8.7344e-02, 4.3321e-02, -3.3282e-03, -4.6665e-03, 1.9341e-03, -2.5735e-04),
    8: (0.0, 2.1891e-02, -6.1616e-02, 2.9631e-02, 1.8379e-03, -7.6058e-03, 3.019e-03, -4.141e-04),
    9: (0.0, -3.6304e-03, -5.8756e-03, 7.4952e-03, -8.6491e-03, 4.6416e-03, -1.1967e-03, 1.1769e-04),
    10: (0.0, -1.8136e-02, 5.0279e-03, -1.5752e-02, 1.3748e-02, -8.445e-03, 2.7156e-03, -3.6568e-04),
    11: (0.0, -7.0975e-02, 4.5221e-02, -1.7177e-02, 3.5325e-03, -3.8888e-04, 2.1586e-05, -4.2479e-07),
    12: (2.856, -1.0989e-01, 4.4999e-02, -1.2271e-02, 1.7068e-03, -8.5947e-05, -2.5565e-06, 3.0394e-07),
    13: (0.0, -6.2283e-02, 2.3082e-02, -5.1307e-03, 6.5803e-04, -5.0545e-05, 2.1602e-06, -3.9717e-08),
    14: (0.0, 4.1555e-02, -2.2072e-03, -7.0478e-04, 1.4436e-04, -1.0939e-05, 3.3282e-07, -2.1412e-09),
    15: (0.0, 5.5981e-02, -1.4211e-02, 1.9668e-03, -1.4583e-04, 5.3986e-06, -7.4968e-08, -1.6386e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460665B2/embodiment-1")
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
