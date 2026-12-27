"""US12386152B2/embodiment-3: miniature camera lens, 7 elements, 6.755 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.755 / 2.27
HALF_FIELD = 41.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.368, None),  # 1: stop
    (2.799, 0.671, (1.5346, 55.69)),
    (-67.314, 0.112, None),
    (-7.383, 0.379, (1.5346, 55.69)),
    (-7.032, 0.05, None),  # 5
    (22.139, 0.342, (1.67, 19.39)),
    (3.566, 0.069, None),
    (5.206, 0.406, (1.67, 19.39)),
    (12.183, 0.444, None),
    (-12.987, 0.746, (1.5444, 55.82)),  # 10
    (-6.388, 0.963, None),
    (20.185, 1.33, (1.5661, 37.71)),
    (41.743, 0.833, None),
    (-62.182, 0.628, (1.5438, 56.03)),
    (3.626, 0.503, None),  # 15
    (INF, 0.211, (1.5168, 64.2)),
    (INF, 0.263, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.075329, -4.2033e-03, 1.9749e-03, -5.2749e-03, 4.2718e-03, -2.0145e-03, 4.2653e-04, -2.4649e-05, 0.0, 0.0),
    3: (0.0, 7.5594e-03, -7.465e-03, 7.0345e-03, -7.6229e-03, 5.9177e-03, -2.5091e-03, 4.6506e-04, 0.0, 0.0),
    4: (0.0, 4.3999e-02, -3.9857e-02, 4.8937e-02, -6.6995e-02, 6.8677e-02, -4.5756e-02, 1.8646e-02, -4.2155e-03, 4.1028e-04),
    5: (0.0, 3.786e-02, -3.5165e-02, 1.472e-03, 3.8146e-02, -5.4824e-02, 3.9456e-02, -1.6127e-02, 3.5712e-03, -3.341e-04),
    6: (0.0, -3.3808e-02, 1.7952e-02, -2.5394e-03, 4.3636e-03, -1.0065e-02, 8.649e-03, -3.7918e-03, 8.8524e-04, -8.7607e-05),
    7: (0.0, -3.2388e-02, 1.0755e-02, 8.2881e-03, -2.2091e-02, 3.1027e-02, -2.6693e-02, 1.343e-02, -3.7079e-03, 4.4802e-04),
    8: (0.0, 3.0121e-02, -3.4746e-02, 2.4066e-02, -1.451e-02, 8.774e-03, -3.5709e-03, 6.2205e-04, 0.0, 0.0),
    9: (0.0, 2.4011e-02, -1.5427e-02, 1.7352e-02, -2.0211e-02, 1.5008e-02, -5.724e-03, 8.0876e-04, 1.2569e-04, -3.8304e-05),
    10: (0.0, -1.3754e-02, -1.8431e-02, 3.1929e-02, -3.9025e-02, 2.5845e-02, -9.2469e-03, 1.404e-03, 0.0, 0.0),
    11: (0.0, -2.1624e-02, -5.8826e-03, 8.022e-03, -7.4684e-03, 3.5587e-03, -9.0415e-04, 9.6147e-05, 0.0, 0.0),
    12: (0.0, -1.9763e-02, 5.1921e-03, -9.5181e-03, 7.2898e-03, -3.4103e-03, 9.8152e-04, -1.7161e-04, 1.6653e-05, -6.7925e-07),
    13: (0.0, -1.7499e-03, -2.3066e-03, 9.6196e-05, 1.1553e-04, -3.706e-05, 5.4534e-06, -4.2272e-07, 1.664e-08, -2.6266e-10),
    14: (0.0, -3.9835e-02, 4.9937e-03, -4.1625e-04, 5.2547e-05, -5.7905e-06, 3.7895e-07, -1.4019e-08, 2.744e-10, -2.2177e-12),
    15: (-1.0, -3.9954e-02, 6.5722e-03, -9.0776e-04, 8.9761e-05, -5.6775e-06, 2.1355e-07, -4.316e-09, 3.5949e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386152B2/embodiment-3")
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
