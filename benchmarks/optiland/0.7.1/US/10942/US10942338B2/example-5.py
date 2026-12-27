"""US10942338B2/example-5: wide-angle lens, 5 elements, 1.88 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.88 / 2.3
HALF_FIELD = 55.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-50047.73, 0.2565, (1.535, 55.66)),  # 1
    (4.4995, 0.4798, None),
    (INF, 0.0632, None),  # 3: stop
    (INF, 0.5979, (1.544, 55.86)),
    (-1.2085, 0.0663, None),  # 5
    (3.2109, 0.236, (1.661, 20.37)),
    (1.8214, 0.2503, None),
    (-3.3776, 0.8368, (1.535, 55.66)),
    (-0.6513, 0.159, None),
    (2.5933, 0.4123, (1.661, 20.37)),  # 10
    (0.6901, 0.2919, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.5853, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.07815e-01, -3.226339e-01, 2.37613e-01, -5.694602e-02, -6.401284e-02, 2.631158e-02, 0.0),
    2: (0.0, 5.527471e-01, 2.47307e-01, -2.801267e+00, 8.432161e+00, -1.189825e+01, 6.288743e+00, 0.0),
    4: (0.0, -1.257794e-01, -2.964644e-01, 3.783289e-01, -4.967681e+00, -1.75509e-11, 0.0, 0.0),
    5: (0.0, -3.310723e-02, -4.265178e-01, 1.938538e+00, -7.472022e+00, 1.335492e+01, -1.773782e+01, 9.567404e+00),
    6: (0.0, -2.474569e-01, -1.491749e-01, 9.354945e-01, -2.442175e+00, 2.869132e+00, -1.633924e+00, 0.0),
    7: (0.0, -2.226701e-01, 4.741521e-02, 3.228709e-03, -9.019716e-02, 2.592506e-02, -9.325691e-03, 0.0),
    8: (0.0, 2.040155e-01, -3.04032e-02, -2.263929e-02, -4.059439e-04, -3.153476e-03, 9.700197e-03, -1.619099e-03),
    9: (-2.983373, -1.33991e-01, 5.422087e-02, 3.137722e-02, 2.35375e-02, -1.080218e-03, -3.082856e-03, -1.519205e-03),
    10: (0.0, -2.183616e-01, -3.910626e-03, 8.975682e-03, -3.161193e-03, -2.177761e-03, 6.200943e-04, 3.987865e-04),
    11: (-5.217413, -1.005765e-01, 2.381574e-02, -2.402281e-03, -8.905137e-04, 1.723331e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10942338B2/example-5")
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
