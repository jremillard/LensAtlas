"""US11693219B2/embodiment-3: miniature camera lens, 8 elements, 8.882 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.882 / 2.2
HALF_FIELD = 23.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6, None),  # 1: stop
    (3.008, 0.93, (1.5444, 55.82)),
    (13.446, 0.288, None),
    (88.446, 0.495, (1.67, 19.39)),
    (20.475, 0.487, None),  # 5
    (-107.268, 0.663, (1.67, 19.39)),
    (13.483, 0.034, None),
    (7.965, 0.434, (1.5346, 55.7)),
    (32.052, 1.75, None),
    (-51.758, 0.839, (1.5844, 28.22)),  # 10
    (-10.457, 0.28, None),
    (6.304, 0.184, (1.5346, 55.7)),
    (5.709, 0.106, None),
    (7895.598, 0.249, (1.5346, 55.7)),
    (-30.258, 0.552, None),  # 15
    (-17.781, 0.237, (1.5346, 55.7)),
    (4.366, 0.282, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 1.238, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.31927, 1.9863e-03, -7.6081e-05, 8.1704e-05, -3.0693e-05, 4.1798e-06, -2.8662e-07, 1.0708e-08, -2.0874e-10, 1.6671e-12),
    3: (-75.176, -1.505e-03, 4.5786e-03, -2.8514e-03, 9.0977e-04, -1.7286e-04, 2.0217e-05, -1.4267e-06, 5.5538e-08, -9.1209e-10),
    4: (-1.919, -3.5537e-03, 9.0852e-03, -2.3713e-03, -2.2897e-04, 4.1569e-04, -1.4602e-04, 2.4488e-05, -1.6817e-06, 0.0),
    5: (-0.51334, -3.0106e-05, 6.9831e-03, -6.0301e-04, -1.7227e-04, -7.9527e-05, 1.6569e-04, -7.564e-05, 1.5356e-05, -1.1377e-06),
    6: (-90.0, -2.337e-02, 3.7201e-03, 6.7433e-04, -1.0935e-03, 7.6293e-04, -3.4756e-04, 1.0127e-04, -1.6337e-05, 1.1525e-06),
    7: (-80.434, -1.841e-02, 2.4274e-03, 2.0817e-03, -2.1523e-03, 1.1382e-03, -3.914e-04, 8.9465e-05, -1.1845e-05, 6.8525e-07),
    8: (11.902, -4.8138e-03, 7.6115e-04, 1.8944e-03, -1.9803e-03, 9.3734e-04, -2.8278e-04, 5.6037e-05, -6.2794e-06, 2.8919e-07),
    9: (90.0, 5.7123e-04, -2.6359e-04, 1.0399e-03, -9.6064e-04, 3.8202e-04, -9.4965e-05, 1.4622e-05, -9.5623e-07, 0.0),
    10: (61.146, -1.8419e-03, -9.7798e-03, 5.1243e-03, -2.4725e-03, 7.0671e-04, -1.2659e-04, 1.1465e-05, -2.541e-07, 0.0),
    11: (1.6701, -6.0373e-03, -1.0414e-02, 1.038e-02, -6.3124e-03, 2.3649e-03, -5.7104e-04, 8.6928e-05, -7.6338e-06, 2.9787e-07),
    12: (-6.506, -7.0442e-02, 1.1181e-02, 3.0798e-03, -3.7677e-03, 1.5719e-03, -3.6118e-04, 4.7769e-05, -3.4495e-06, 1.0644e-07),
    13: (-4.0773, -5.8828e-02, 1.8273e-02, -3.9858e-03, -4.05e-05, 2.7318e-04, -7.1685e-05, 8.721e-06, -5.2099e-07, 1.2276e-08),
    14: (-17.68, 2.1988e-04, -1.6964e-02, 1.4367e-02, -6.9137e-03, 1.9515e-03, -3.301e-04, 3.301e-05, -1.8079e-06, 4.1988e-08),
    15: (90.0, 7.7556e-03, -2.1238e-02, 1.4103e-02, -5.8533e-03, 1.5209e-03, -2.429e-04, 2.3147e-05, -1.2112e-06, 2.6864e-08),
    16: (16.597, -5.3984e-02, 1.3126e-02, -2.0718e-03, -2.2362e-06, 8.0469e-05, -1.6343e-05, 1.529e-06, -7.0441e-08, 1.283e-09),
    17: (-8.0311, -6.1041e-02, 1.9656e-02, -5.4356e-03, 1.1449e-03, -1.7493e-04, 1.8524e-05, -1.2797e-06, 5.1341e-08, -8.9649e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11693219B2/embodiment-3")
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
