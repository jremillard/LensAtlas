"""US10534160B2/embodiment-1: miniature camera lens, 6 elements, 4.188 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.188 / 2.2
HALF_FIELD = 42.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.832, 0.667, (1.5439, 55.95)),
    (6.333, 0.048, None),
    (6.581, 0.225, (1.7174, 29.52)),
    (3.511, 0.321, None),  # 5
    (-46.995, 0.46, (1.5439, 55.95)),
    (-4.238, 0.341, None),
    (-4.834, 0.172, (1.6355, 23.97)),
    (-8.673, 0.336, None),
    (3.161, 0.426, (1.713, 53.87)),  # 10
    (1480.322, 0.803, None),
    (-1.321, 0.256, (1.5352, 56.12)),
    (-10.391, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.332, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.22588, 1.0064e-02, -4.3103e-03, -4.8664e-03, 1.3054e-02, -5.666e-03, 2.9761e-03, -7.3364e-03),
    3: (15.006, -1.4094e-01, 1.0661e-01, -2.8224e-02, -2.984e-02, 1.1126e-02, 5.4723e-03, -9.435e-03),
    4: (19.599, -1.6169e-01, 1.6416e-01, -6.2896e-02, -2.4597e-02, 9.6898e-03, 1.0854e-02, -6.3335e-03),
    5: (5.6386, -4.7359e-02, 8.4573e-02, -2.7088e-02, 1.1095e-02, -4.0731e-02, 4.0421e-02, -1.1211e-02),
    6: (0.0, -6.1935e-02, 2.281e-03, 2.9296e-03, -9.2869e-03, 2.5149e-02, -2.878e-02, 1.4598e-02),
    7: (1.887, -7.1631e-02, -1.4454e-02, 4.6326e-03, 2.8593e-03, -1.358e-02, 9.512e-03, -1.3512e-03),
    8: (-47.231, -1.2406e-01, 7.0329e-02, -1.4122e-02, -1.259e-04, 2.5121e-03, -1.2812e-03, 1.5315e-04),
    9: (-3.4055, -1.2185e-01, 6.1037e-02, -7.6615e-04, -2.0872e-03, -3.2261e-04, 1.1216e-04, -9.2064e-07),
    10: (-0.60837, -5.7458e-02, -6.6153e-04, -5.7505e-04, -9.4704e-04, 5.8938e-04, -1.8748e-04, 2.5274e-05),
    11: (452520.0, 3.022e-02, -3.1945e-02, 8.985e-03, -1.5507e-03, 1.7839e-04, -1.5787e-05, 8.8404e-07),
    12: (-1.7146, 2.218e-02, -1.5691e-02, 5.8198e-03, -9.8984e-04, 8.972e-05, -4.2065e-06, 8.604e-08),
    13: (-251.02, 4.71e-03, -8.4114e-03, 2.6417e-03, -5.1216e-04, 5.2717e-05, -2.6574e-06, 5.9068e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10534160B2/embodiment-1")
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
