"""US11467381B2/embodiment-2: miniature camera lens, 8 elements, 9.03 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.03 / 1.95
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.125, None),  # 1: stop
    (2.984, 1.301, (1.5444, 55.82)),
    (9.03, 0.039, None),
    (9.191, 0.3, (1.67, 19.39)),
    (5.94, 0.536, None),  # 5
    (72.273, 0.309, (1.6032, 28.29)),
    (19.882, 0.072, None),
    (17.592, 0.463, (1.6032, 28.29)),
    (-44.059, 0.338, None),
    (33.79, 0.35, (1.67, 19.39)),  # 10
    (16.609, 0.73, None),
    (-8.943, 0.5, (1.6032, 28.29)),
    (-28.178, 0.341, None),
    (4.024, 0.543, (1.5661, 37.71)),
    (14.225, 1.965, None),  # 15
    (-5.224, 0.836, (1.5346, 55.7)),
    (10.817, 0.43, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.454, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0039941, 5.1344e-04, -1.4412e-04, 3.1253e-04, -2.3031e-04, 9.9341e-05, -2.4304e-05, 3.1451e-06, -1.7329e-07, 0.0),
    3: (-8.8294, -2.0941e-02, 1.3793e-02, -4.7704e-03, 8.7584e-04, -5.8341e-05, -4.0324e-06, 5.4015e-07, 0.0, 0.0),
    4: (-1.7438, -2.1914e-02, 1.547e-02, -5.0207e-03, 7.436e-04, 2.0749e-05, -1.731e-05, 1.2557e-06, 0.0, 0.0),
    5: (-8.7498, 2.2621e-03, 6.7936e-03, -4.9762e-03, 4.9123e-03, -4.0334e-03, 2.1489e-03, -6.7835e-04, 1.1655e-04, -8.4217e-06),
    6: (10.0, -1.3564e-02, 4.2144e-03, -2.9359e-03, 3.08e-03, -2.4289e-03, 1.2842e-03, -4.1546e-04, 7.4806e-05, -5.7018e-06),
    7: (-10.0, -2.3452e-02, 3.9541e-03, -2.7722e-03, 2.3278e-03, -1.0158e-03, 2.2681e-04, -1.9282e-05, 0.0, 0.0),
    8: (56.827, -1.1993e-02, 2.2233e-03, -5.5088e-03, 4.4339e-03, -1.9385e-03, 4.2862e-04, -3.824e-05, 0.0, 0.0),
    9: (-90.0, -3.055e-03, -1.7766e-03, 2.708e-03, -3.4268e-03, 2.1896e-03, -8.4834e-04, 1.9187e-04, -2.2983e-05, 1.0914e-06),
    10: (-10.0, -2.3298e-02, -3.6804e-03, 4.5526e-03, -3.0229e-03, 1.1356e-03, -2.0535e-04, -5.9115e-06, 7.8832e-06, -8.1357e-07),
    11: (-2.8551, -1.8017e-02, -2.6667e-03, 2.8026e-03, -1.6685e-03, 6.2665e-04, -1.4556e-04, 1.8498e-05, -9.4396e-07, 0.0),
    12: (7.401, -1.035e-02, 2.3735e-03, -1.2349e-03, 4.9952e-04, -2.5784e-04, 8.7956e-05, -1.6642e-05, 1.5915e-06, -5.9e-08),
    13: (10.0, -3.7239e-02, 9.0368e-03, -2.1092e-03, 4.0326e-04, -8.3167e-05, 1.67e-05, -2.0874e-06, 1.3294e-07, -3.3504e-09),
    14: (-6.0379, -7.1497e-03, -8.667e-04, -2.2495e-04, 4.4869e-05, -1.4735e-06, -1.1522e-07, 9.3027e-09, -2.0901e-10, 1.0322e-12),
    15: (-9.6907, 1.4858e-02, -6.0917e-03, 6.557e-04, -1.1787e-05, -5.4748e-06, 7.5392e-07, -4.7067e-08, 1.4711e-09, -1.8459e-11),
    16: (-18.126, -2.3857e-02, 4.5763e-03, -5.0624e-04, 3.5954e-05, -1.6571e-06, 4.9219e-08, -9.0899e-10, 9.4901e-12, -4.2742e-14),
    17: (-10.28, -1.4297e-02, 1.8068e-03, -1.5684e-04, 8.9216e-06, -3.2061e-07, 6.5554e-09, -5.509e-11, -2.3803e-13, 5.2012e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467381B2/embodiment-2")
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
