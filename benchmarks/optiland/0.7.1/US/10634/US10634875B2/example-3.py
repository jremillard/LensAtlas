"""US10634875B2/example-3: miniature camera lens, 6 elements, 3.9 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.25
HALF_FIELD = 43.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2264, None),  # 1: stop
    (1.5449, 0.5, (1.5443, 55.86)),
    (5.2851, 0.1002, None),
    (7.0228, 0.22, (1.6503, 21.54)),
    (3.0865, 0.2411, None),  # 5
    (6.3163, 0.3115, (1.5348, 55.66)),
    (137.6029, 0.5255, None),
    (-2.5443, 0.4746, (1.5443, 55.86)),
    (-1.105, 0.0692, None),
    (6.8282, 0.54, (1.5348, 55.66)),  # 10
    (1.2812, 0.387, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.7062, None),
    (-5.8403, 0.395, (1.5348, 55.66)),
    (INF, 0.02, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9466764, 1.953429e-02, 2.120212e-02, -6.474466e-02, 7.315102e-02, -6.475378e-02, 0.0, 0.0),
    3: (0.0, -1.689127e-01, 1.463925e-01, -2.879325e-03, -1.933114e-01, 1.118589e-01, 0.0, 0.0),
    4: (0.0, -2.602519e-01, 4.018207e-01, 1.609778e-01, -1.060481e+00, 1.167969e+00, -4.300008e-01, 0.0),
    5: (0.0, -1.739723e-01, 4.626839e-01, -3.62188e-01, 2.565173e-01, -2.403918e-01, 1.388178e-01, 0.0),
    6: (0.0, -1.747485e-01, 2.973099e-01, -1.222168e+00, 3.165587e+00, -4.818489e+00, 4.019962e+00, -1.35713e+00),
    7: (0.0, -1.37594e-01, 4.17052e-01, -1.776703e+00, 3.842274e+00, -4.648532e+00, 2.953362e+00, -7.412296e-01),
    8: (1.164757, 1.412364e-02, 2.419513e-01, -6.645284e-01, 8.262092e-01, -5.844667e-01, 2.183089e-01, -3.240118e-02),
    9: (-4.271132, -1.552894e-02, 7.392099e-02, -1.749808e-01, 1.733064e-01, -7.984353e-02, 1.742246e-02, -1.469344e-03),
    10: (0.0, -2.588333e-02, -9.798219e-02, 7.33035e-02, -2.354904e-02, 4.036259e-03, -3.624041e-04, 1.347021e-05),
    11: (-7.212934, -4.583988e-02, 5.528229e-03, 6.578103e-04, -5.152735e-04, 1.04323e-04, -1.034742e-05, 4.419441e-07),
    14: (0.0, 1.748333e-02, -9.227672e-04, -8.346137e-05, 1.452021e-05, -7.321519e-07, 1.090017e-08, 1.256415e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10634875B2/example-3")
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
