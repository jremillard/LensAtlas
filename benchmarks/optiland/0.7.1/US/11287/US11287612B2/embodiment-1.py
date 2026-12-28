"""US11287612B2/embodiment-1: miniature camera lens, 6 elements, 3.463 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.463 / 2.6
HALF_FIELD = 42.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.744, 0.358, (1.5439, 55.95)),
    (3.318, 0.05, None),
    (2.707, 0.545, (1.5439, 55.95)),
    (-2.578, 0.45, None),  # 5
    (-1.353, 0.304, (1.5843, 28.25)),
    (-1.222, 0.05, None),
    (-2.321, 0.28, (1.6713, 19.24)),
    (4.621, 0.122, None),
    (2.627, 0.773, (1.6509, 21.52)),  # 10
    (-6.092, 0.365, None),
    (20.195, 0.514, (1.5672, 37.49)),
    (1.385, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.19, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.63845, -9.8997e-02, 4.1649e-02, -4.789e-01, 7.5211e-01, -1.6014e-01, 1.568e-01, -8.3591e-01, 0.0, 0.0),
    3: (0.0, -1.4475e-01, -5.0969e-02, -3.4274e-01, 1.2572e+00, 1.8049e-02, 2.8628e-01, -3.4473e-01, 0.0, 0.0),
    4: (0.0, -1.0497e-01, -3.0599e-02, -5.4705e-01, 1.1655e+00, 5.0972e-01, -1.7865e-01, -2.8035e-01, 0.0, 0.0),
    5: (0.0, -1.3819e-01, -1.0252e-01, 3.6131e-02, 1.1362e-01, -2.5388e-01, 6.0457e-02, 7.9068e-01, 0.0, 0.0),
    6: (0.35295, -3.0477e-01, 1.3262e-01, 1.426e-01, 5.0828e-01, -5.0087e-02, -4.4293e-01, -1.2715e-01, 0.0, 0.0),
    7: (-1.661, -1.7034e-01, -5.6062e-02, 3.1359e-02, 1.1483e-01, 5.3955e-02, 9.0876e-03, -1.7506e-01, 0.0, 0.0),
    8: (-8.5232, -9.8466e-02, 7.0595e-02, -4.733e-01, 6.6393e-01, -9.0553e-01, 6.3123e-01, -9.2843e-02, 0.0, 0.0),
    9: (0.0, -3.2085e-01, 3.7949e-01, -5.7281e-01, 6.8537e-01, -6.4453e-01, 3.4133e-01, -6.2625e-02, 0.0, 0.0),
    10: (0.0, -1.6147e-01, 2.1646e-02, -4.6515e-02, 9.1631e-02, -1.0124e-01, 3.5119e-02, -2.9468e-03, 0.0, 0.0),
    11: (-8.2637, 1.6513e-01, -2.0745e-01, 1.4501e-01, -6.8003e-02, 1.9463e-02, -2.9427e-03, 1.762e-04, 0.0, 0.0),
    12: (37.06, -1.7238e-01, -8.5299e-03, 1.3258e-01, -1.4313e-01, 7.8098e-02, -2.3874e-02, 4.128e-03, -3.7741e-04, 1.4182e-05),
    13: (-4.224, -1.8824e-01, 1.4263e-01, -8.2449e-02, 3.3404e-02, -9.3291e-03, 1.682e-03, -1.7746e-04, 9.1386e-06, -1.3405e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287612B2/embodiment-1")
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
