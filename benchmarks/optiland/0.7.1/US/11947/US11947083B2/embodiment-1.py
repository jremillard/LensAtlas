"""US11947083B2/embodiment-1: miniature camera lens, 9 elements, 7.037 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.037 / 2
HALF_FIELD = 39.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.505, None),  # 1: stop
    (3.062, 0.43, (1.5346, 55.69)),
    (2.564, 0.03, None),
    (2.318, 0.601, (1.5346, 55.69)),
    (23.25, 0.104, None),  # 5
    (7.917, 0.201, (1.64, 23.54)),
    (3.725, 0.891, None),
    (-12.069, 0.468, (1.5346, 55.69)),
    (-7.145, 0.04, None),
    (-19.36, 0.516, (1.6153, 25.94)),  # 10
    (22.063, 0.035, None),
    (36.786, 0.675, (1.5438, 56.03)),
    (-47.638, 0.15, None),
    (5.032, 0.418, (1.5346, 55.69)),
    (7.867, 0.648, None),  # 15
    (3.843, 0.792, (1.5346, 55.69)),
    (6.481, 1.453, None),
    (-7.361, 0.607, (1.5346, 55.69)),
    (5.576, 0.203, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.58304, -4.1482e-04, 7.0778e-04, 1.1209e-03, -2.1143e-03, 1.6794e-03, -7.8285e-04, 2.1848e-04, -3.4028e-05, 2.272e-06),
    3: (-4.8709, -4.7817e-02, 2.826e-02, -1.5334e-02, 7.3889e-03, -2.1761e-03, 1.6323e-04, 1.014e-04, -3.1505e-05, 2.8945e-06),
    4: (0.49505, -8.1552e-02, 3.0804e-02, -1.806e-02, 9.5816e-03, -3.9039e-03, 1.1136e-03, -2.5097e-04, 4.3633e-05, -4.1859e-06),
    5: (-39.816, 3.3674e-03, -2.5833e-03, 3.792e-03, -5.2785e-03, 5.1026e-03, -3.0909e-03, 1.1243e-03, -2.2421e-04, 1.8863e-05),
    6: (-89.88, 4.7503e-03, -2.8765e-03, 1.0604e-02, -1.3219e-02, 1.0173e-02, -5.1114e-03, 1.6389e-03, -3.0293e-04, 2.4313e-05),
    7: (2.5639, -2.116e-02, 1.3375e-02, -4.278e-03, -1.9106e-03, 3.5639e-03, -2.3639e-03, 8.9455e-04, -1.8639e-04, 1.6216e-05),
    8: (44.731, -1.2817e-02, -6.2784e-04, -3.1573e-03, 4.3037e-03, -3.7919e-03, 2.1407e-03, -7.3976e-04, 1.4786e-04, -1.2844e-05),
    9: (12.718, 9.544e-03, -7.1052e-02, 7.7336e-02, -5.1973e-02, 2.3392e-02, -6.909e-03, 1.2505e-03, -1.1867e-04, 3.9713e-06),
    10: (83.668, 1.0248e-02, -6.6216e-02, 6.9472e-02, -4.6099e-02, 2.1051e-02, -6.4468e-03, 1.2473e-03, -1.3651e-04, 6.4163e-06),
    11: (-88.785, -2.8185e-02, -3.5144e-03, 6.9768e-03, -4.0788e-03, 1.5459e-03, -3.814e-04, 5.7981e-05, -4.8869e-06, 1.7411e-07),
    12: (146.67, -3.1049e-02, 2.0031e-03, 6.0211e-03, -3.487e-03, 1.006e-03, -1.7048e-04, 1.7169e-05, -9.5553e-07, 2.2723e-08),
    13: (25.715, -2.6787e-03, -1.8214e-02, 1.1412e-02, -3.7136e-03, 7.1656e-04, -8.5138e-05, 6.2555e-06, -2.6568e-07, 5.0208e-09),
    14: (1.6247, 9.744e-03, -1.1323e-02, 4.8907e-03, -1.6515e-03, 4.0189e-04, -6.8112e-05, 7.3958e-06, -4.5466e-07, 1.1875e-08),
    15: (-15.4, -5.1492e-03, 1.1996e-02, -6.5542e-03, 1.9149e-03, -3.4859e-04, 3.9206e-05, -2.5675e-06, 8.4048e-08, -8.7914e-10),
    16: (-2.5253, -2.4942e-02, 1.2486e-03, -1.5962e-04, 1.361e-04, -5.8459e-05, 1.1246e-05, -1.1027e-06, 5.4269e-08, -1.0596e-09),
    17: (-0.94224, -6.2922e-03, -4.8593e-03, 1.7522e-03, -3.4697e-04, 4.2503e-05, -3.177e-06, 1.4058e-07, -3.3877e-09, 3.4325e-11),
    18: (-7.7477, -2.1244e-02, 2.5066e-03, -1.2816e-04, 6.1681e-06, -4.4293e-07, 2.4197e-08, -7.3186e-10, 1.1018e-11, -6.3504e-14),
    19: (-2.261, -2.0776e-02, 3.2044e-03, -3.7038e-04, 3.0125e-05, -1.65e-06, 5.7032e-08, -1.1441e-09, 1.1555e-11, -4.097e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11947083B2/embodiment-1")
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
