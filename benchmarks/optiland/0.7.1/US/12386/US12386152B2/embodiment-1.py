"""US12386152B2/embodiment-1: miniature camera lens, 7 elements, 6.979 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.979 / 2.23
HALF_FIELD = 41.595

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.587, None),  # 1: stop
    (2.389, 0.757, (1.5346, 55.69)),
    (10.23, 0.266, None),
    (-31.352, 0.438, (1.5346, 55.69)),
    (-8.958, 0.05, None),  # 5
    (-5.489, 0.33, (1.67, 19.39)),
    (-17.733, 0.319, None),
    (22.697, 0.452, (1.67, 19.39)),
    (67.957, 0.365, None),
    (-3.159, 0.673, (1.5444, 55.82)),  # 10
    (-2.474, 1.156, None),
    (68.088, 0.753, (1.5661, 37.71)),
    (3.657, 0.45, None),
    (5.959, 0.833, (1.5438, 56.03)),
    (4.261, 0.5, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -9.8157e-04, 9.9795e-03, -2.5415e-02, 4.0551e-02, -3.9698e-02, 2.4161e-02, -8.8811e-03, 1.8026e-03, -1.5429e-04),
    3: (0.0, 1.3657e-03, -1.179e-02, 3.7698e-02, -6.871e-02, 7.814e-02, -5.5973e-02, 2.4636e-02, -6.0807e-03, 6.4783e-04),
    4: (0.0, -1.0985e-02, -9.8822e-04, 1.3266e-03, -4.9481e-03, 8.45e-03, -8.1807e-03, 4.7083e-03, -1.474e-03, 1.9392e-04),
    5: (0.0, -2.7993e-02, 1.862e-03, 2.1436e-02, -4.0745e-02, 3.9179e-02, -2.1259e-02, 6.3157e-03, -9.0274e-04, 4.1227e-05),
    6: (0.0, 1.4823e-02, 1.2887e-02, -6.3258e-03, -1.1139e-02, 2.225e-02, -1.7448e-02, 7.2534e-03, -1.5845e-03, 1.4642e-04),
    7: (0.0, 2.2199e-02, 1.3606e-02, -2.1431e-02, 2.294e-02, -2.0589e-02, 1.4022e-02, -6.1796e-03, 1.5257e-03, -1.6153e-04),
    8: (0.0, -4.9855e-02, -6.5283e-03, 1.3453e-02, -3.2251e-02, 3.7585e-02, -2.7995e-02, 1.2921e-02, -3.2782e-03, 3.4411e-04),
    9: (0.0, -4.2673e-02, 6.3752e-03, -1.3762e-02, 1.2432e-02, -6.8905e-03, 1.7212e-03, 3.4702e-04, -2.8249e-04, 4.4203e-05),
    10: (0.0, -1.3488e-02, 9.614e-03, -1.2768e-02, 2.3084e-02, -2.2374e-02, 1.282e-02, -4.2545e-03, 7.4783e-04, -5.3515e-05),
    11: (0.0, -6.0928e-03, 6.0089e-03, 3.1183e-03, -4.1078e-03, 3.1175e-03, -1.2952e-03, 2.9204e-04, -3.4268e-05, 1.684e-06),
    12: (0.0, -8.0713e-02, 3.3458e-02, -1.5607e-02, 5.6182e-03, -1.3895e-03, 2.1752e-04, -2.1645e-05, 1.4147e-06, -4.9231e-08),
    13: (0.0, -1.1244e-01, 4.1809e-02, -1.5478e-02, 4.2839e-03, -7.9483e-04, 9.4114e-05, -6.7734e-06, 2.6934e-07, -4.5389e-09),
    14: (0.0, -7.195e-02, 1.3398e-02, -1.5463e-03, 1.2712e-04, -7.5327e-06, 3.1128e-07, -8.4415e-09, 1.3419e-10, -9.4331e-13),
    15: (-1.0, -4.4436e-02, 9.8922e-03, -1.4358e-03, 1.3139e-04, -7.5633e-06, 2.6618e-07, -5.3138e-09, 5.0066e-11, -1.1458e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386152B2/embodiment-1")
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
