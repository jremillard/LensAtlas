"""US12032128B2/embodiment-2: miniature camera lens, 8 elements, 7.741 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.741 / 2.4
HALF_FIELD = 21.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.3, None),  # 1: stop
    (2.716, 0.877, (1.5444, 55.82)),
    (-9.009, 0.05, None),
    (60.197, 0.362, (1.661, 20.53)),
    (-31.349, 0.086, None),  # 5
    (-11.414, 0.369, (1.5444, 55.82)),
    (-14.431, 0.07, None),
    (-3.805, 0.3, (1.64, 23.54)),
    (7.758, 0.122, None),
    (2.213, 0.765, (1.5661, 37.71)),  # 10
    (2.019, 1.449, None),
    (-15.32, 0.786, (1.5444, 55.82)),
    (-3.409, 0.159, None),
    (-3.074, 0.528, (1.661, 20.53)),
    (-2.833, 0.593, None),  # 15
    (20.22, 0.3, (1.5346, 55.69)),
    (3.036, 0.3, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.781, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26973, -7.9326e-04, 1.8584e-04, -2.1909e-04, -3.5328e-05, 7.1131e-05, 1.388e-05, -3.0216e-05, 1.1515e-05, -1.2691e-06),
    3: (-60.517, 1.5852e-02, -2.8457e-02, 3.4554e-02, -2.5264e-02, 1.2414e-02, -4.2019e-03, 9.6707e-04, -1.337e-04, 8.0233e-06),
    4: (-71.227, 2.4466e-02, -4.3392e-02, 3.754e-02, -1.8123e-02, 3.699e-03, 1.9567e-04, -1.2218e-04, -2.5482e-05, 7.8174e-06),
    5: (99.0, 3.5987e-02, -8.6748e-02, 9.6676e-02, -6.2485e-02, 2.1909e-02, -2.2919e-03, -1.0696e-03, 3.8907e-04, -3.7969e-05),
    6: (-99.0, 1.765e-02, -1.0037e-01, 1.8725e-01, -1.9343e-01, 1.2984e-01, -5.7525e-02, 1.6372e-02, -2.7415e-03, 2.0819e-04),
    7: (48.384, -2.9454e-02, -6.2781e-02, 1.9108e-01, -2.4942e-01, 2.0684e-01, -1.136e-01, 4.0013e-02, -8.1751e-03, 7.3803e-04),
    8: (-14.1, 9.0275e-02, -1.1948e-01, 1.3989e-01, -1.2152e-01, 7.9761e-02, -3.8986e-02, 1.3208e-02, -2.705e-03, 2.5049e-04),
    9: (31.394, 3.2793e-02, 1.1443e-01, -2.9664e-01, 4.9593e-01, -5.616e-01, 4.2892e-01, -2.1157e-01, 6.0722e-02, -7.7092e-03),
    10: (-12.44, 1.3857e-02, 5.5367e-02, -1.2927e-01, 2.2785e-01, -2.6443e-01, 2.0148e-01, -9.6825e-02, 2.6565e-02, -3.161e-03),
    11: (-7.1393, 8.1694e-02, -5.4441e-02, 5.7842e-02, -5.5965e-02, 4.8524e-02, -3.4079e-02, 1.7547e-02, -5.6761e-03, 8.5077e-04),
    12: (62.917, 1.2275e-03, -1.5469e-02, 2.4578e-02, -2.4438e-02, 1.5323e-02, -6.1444e-03, 1.5401e-03, -2.1969e-04, 1.3579e-05),
    13: (-1.7276, 1.1384e-01, -2.0085e-01, 2.0713e-01, -1.4013e-01, 6.2584e-02, -1.8311e-02, 3.3665e-03, -3.5145e-04, 1.5826e-05),
    14: (-21.848, 7.9128e-02, -1.7899e-01, 1.7397e-01, -1.0648e-01, 4.1703e-02, -1.0295e-02, 1.5e-03, -1.1157e-04, 2.9297e-06),
    15: (-1.2843, 8.2447e-02, -1.0124e-01, 7.2518e-02, -3.594e-02, 1.2131e-02, -2.7332e-03, 3.9061e-04, -3.2079e-05, 1.1737e-06),
    16: (-97.551, -4.0074e-02, -4.1306e-03, 8.0412e-03, -2.9333e-03, 5.9045e-04, -7.2237e-05, 5.2935e-06, -2.1134e-07, 3.4472e-09),
    17: (-15.308, -3.1991e-02, 1.4504e-03, 2.0602e-03, -7.838e-04, 1.44e-04, -1.4745e-05, 7.8009e-07, -1.2404e-08, -3.6103e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12032128B2/embodiment-2")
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
