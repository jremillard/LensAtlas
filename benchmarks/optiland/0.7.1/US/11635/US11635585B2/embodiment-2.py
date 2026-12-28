"""US11635585B2/embodiment-2: miniature camera lens, 4 elements, 2.745 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.745 / 2.2
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.35, 0.602, (1.5444, 55.82)),
    (14.978, 0.11, None),
    (3.518, 0.24, (1.661, 20.53)),
    (2.354, 0.281, None),  # 5
    (-2.502, 0.809, (1.5444, 55.82)),
    (-0.713, 0.035, None),
    (8.628, 0.428, (1.5444, 55.82)),
    (0.715, 0.656, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.5568, -6.5389e-02, 4.4068e+00, -5.8114e+01, 4.4982e+02, -2.1972e+03, 6.8046e+03, -1.298e+04, 1.3925e+04, -6.4365e+03),
    3: (75.895, -3.1134e-01, -1.2886e+00, 1.3011e+01, -8.1693e+01, 3.2218e+02, -7.7764e+02, 1.0769e+03, -7.3443e+02, 1.5512e+02),
    4: (-31.111, -2.906e-01, 3.5436e-01, -8.5204e+00, 7.1513e+01, -3.1456e+02, 8.4641e+02, -1.3995e+03, 1.319e+03, -5.4651e+02),
    5: (5.2772, -1.2928e-01, 6.6491e-01, -9.0156e+00, 6.5773e+01, -2.7696e+02, 7.3947e+02, -1.2368e+03, 1.181e+03, -4.8838e+02),
    6: (7.1568, 3.8124e-01, -5.3452e+00, 5.3227e+01, -3.3426e+02, 1.3316e+03, -3.3403e+03, 5.121e+03, -4.3885e+03, 1.612e+03),
    7: (-2.1256, 3.7767e-01, -2.1796e+00, 6.9717e+00, -1.4763e+01, 2.0791e+01, -1.8117e+01, 9.1936e+00, -2.465e+00, 2.6723e-01),
    8: (-96.922, -4.6913e-01, 5.0066e-01, -4.7959e-01, 5.7073e-01, -4.9394e-01, 2.5965e-01, -8.0323e-02, 1.3527e-02, -9.5598e-04),
    9: (-5.8244, -2.7393e-01, 2.9433e-01, -2.4088e-01, 1.2822e-01, -3.8919e-02, 3.9037e-03, 1.1928e-03, -3.9092e-04, 3.3019e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11635585B2/embodiment-2")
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
