"""US11340435B2/embodiment-2: miniature camera lens, 6 elements, 3.455 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.455 / 1.8
HALF_FIELD = 41.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.288, None),  # 1: stop
    (1.808, 0.436, (1.5445, 55.99)),
    (3.336, 0.065, None),
    (2.149, 0.312, (1.6614, 20.41)),
    (2.018, 0.327, None),  # 5
    (12.555, 0.526, (1.5445, 55.99)),
    (-23.216, 0.159, None),
    (5.492, 0.251, (1.6355, 23.97)),
    (2.567, 0.112, None),
    (9.635, 1.115, (1.5445, 55.99)),  # 10
    (-1.047, 0.262, None),
    (-21.535, 0.499, (1.5352, 56.12)),
    (1.054, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.163, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.71389, -6.3376e-03, 4.0467e-03, 2.0703e-02, -3.3161e-02, 2.4735e-02, 0.0, 0.0),
    3: (-22.864, -1.9393e-01, 4.0853e-01, -4.6926e-01, 3.3582e-01, -1.0736e-01, 0.0, 0.0),
    4: (1.069, -3.3179e-01, 3.386e-01, -1.8773e-01, -9.2459e-02, 1.9845e-01, -1.0088e-01, 0.0),
    5: (-0.063308, -1.0314e-01, 5.9634e-03, 2.4112e-01, -4.3646e-01, 3.4217e-01, -1.1057e-01, 0.0),
    6: (87.286, -3.7634e-02, -3.3297e-02, -3.6396e-02, 7.0523e-02, -7.9404e-02, 0.0, 0.0),
    7: (-90.0, -4.8554e-02, -2.0894e-01, 5.2883e-01, -1.0215e+00, 1.0824e+00, -6.1054e-01, 1.4392e-01),
    8: (9.371, -2.276e-01, -1.0426e-01, 3.4076e-01, -5.6653e-01, 4.1732e-01, -1.0328e-01, 0.0),
    9: (-14.33, -1.3169e-01, 2.0936e-02, 2.3806e-02, -6.5225e-02, 5.1693e-02, -1.5392e-02, 1.4839e-03),
    10: (-90.0, -4.1074e-02, 3.24e-02, -3.8538e-02, 2.4016e-02, -6.7491e-03, 7.0237e-04, 0.0),
    11: (-4.8776, -2.1135e-01, 2.4458e-01, -2.2923e-01, 1.4106e-01, -4.6875e-02, 7.7973e-03, -5.152e-04),
    12: (36.849, -1.5056e-01, 6.7924e-02, -2.3336e-02, 7.4674e-03, -1.5345e-03, 1.6374e-04, -6.9635e-06),
    13: (-5.2616, -7.6854e-02, 3.5787e-02, -1.1632e-02, 2.3934e-03, -3.0435e-04, 2.166e-05, -6.5168e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340435B2/embodiment-2")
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
