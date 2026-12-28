"""US11314053B2/embodiment-3: miniature camera lens, 6 elements, 3.77 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.77 / 2.02
HALF_FIELD = 40.52

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06, None),  # 1: stop
    (2.192, 0.387, (1.5449, 55.93)),
    (-16.685, 0.02, None),
    (-20.556, 0.623, (1.5449, 55.93)),
    (-16.956, 0.063, None),  # 5
    (3.014, 0.215, (1.6713, 19.24)),
    (1.927, 0.363, None),
    (14.888, 0.292, (1.651, 21.51)),
    (6.499, 0.274, None),
    (-7.859, 0.63, (1.5449, 55.93)),  # 10
    (-1.142, 0.505, None),
    (-7.908, 0.364, (1.5449, 55.93)),
    (1.524, 0.757, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.16816, -4.7569e-02, -1.0498e-01, 5.9358e-02, 1.3687e-01, -5.8322e-01, 6.7866e-01, -2.5549e-01),
    3: (0.0, 7.2879e-03, 5.4636e-04, -6.3788e-02, 4.2598e-02, -3.2061e-04, 0.0, 0.0),
    4: (0.0, 1.0831e-01, 3.33e-02, -1.9722e-02, 4.8568e-03, 9.3282e-03, -1.7082e-02, 7.2346e-03),
    5: (0.0, -1.4515e-02, -4.484e-02, 2.1429e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.6246e-01, -6.7827e-03, 8.6707e-03, 1.3254e-02, 3.322e-03, 1.7936e-02, -1.4772e-02),
    7: (-6.9957, -9.1612e-03, -2.6936e-02, 4.6775e-02, -7.6213e-03, -3.9302e-03, 3.6271e-03, 4.9612e-04),
    8: (0.0, -1.6831e-01, 8.3309e-02, 1.0342e-02, -2.3721e-02, -9.0316e-03, 1.8781e-02, -8.7511e-03),
    9: (0.0, -1.8217e-01, 4.8784e-02, 2.835e-03, -3.5854e-03, -2.9053e-03, 1.02e-03, 4.8548e-04),
    10: (-93.55, -6.2203e-02, -4.0898e-02, 2.17e-02, 5.2846e-04, -4.843e-03, -5.0503e-04, 9.0094e-04),
    11: (-3.4873, -6.7338e-02, 2.4168e-02, -1.9796e-03, -1.4474e-03, 4.8896e-04, 3.4881e-04, -1.4343e-04),
    12: (0.0, -3.3157e-02, 8.2793e-03, -6.6202e-04, 2.9737e-05, -1.3834e-06, -9.6213e-08, 1.6389e-08),
    13: (-8.6508, -3.4265e-02, 5.9839e-03, -7.9561e-04, 3.5954e-05, -2.7104e-07, -6.6674e-08, 1.524e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314053B2/embodiment-3")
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
