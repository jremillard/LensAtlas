"""US11314054B2/embodiment-1: miniature camera lens, 6 elements, 3.801 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.801 / 2.02
HALF_FIELD = 41.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (2.191, 0.487, (1.5449, 55.93)),
    (-17.599, 0.057, None),
    (-24.454, 0.405, (1.5449, 55.93)),
    (-15.592, 0.104, None),  # 5
    (3.54, 0.215, (1.6713, 19.24)),
    (2.055, 0.353, None),
    (24.384, 0.302, (1.651, 21.51)),
    (8.338, 0.284, None),
    (-8.213, 0.671, (1.5449, 55.93)),  # 10
    (-1.165, 0.511, None),
    (-9.627, 0.403, (1.5449, 55.93)),
    (1.492, 0.747, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.099128, -3.9662e-02, -1.0952e-01, 7.7256e-02, 1.1012e-01, -5.9173e-01, 6.945e-01, -2.6344e-01),
    3: (0.0, -7.0531e-02, 3.8747e-03, -3.0525e-02, 2.9698e-02, -1.4265e-02, 0.0, 0.0),
    4: (0.0, 6.2793e-02, 4.845e-02, 2.783e-03, 1.2494e-02, 1.6331e-03, -2.6115e-02, 1.2915e-02),
    5: (0.0, 4.8229e-02, -3.7469e-02, 2.3385e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.5271e-01, -2.5888e-04, 8.0159e-03, 7.1128e-03, 6.8933e-03, 2.1722e-02, -1.7354e-02),
    7: (-8.8526, -1.1444e-02, -2.2294e-02, 4.3178e-02, -7.5468e-03, -3.2594e-03, 6.3846e-03, -5.3727e-04),
    8: (0.0, -1.5472e-01, 8.0784e-02, 4.6223e-03, -2.3521e-02, -8.0011e-03, 1.7029e-02, -6.8145e-03),
    9: (0.0, -1.6945e-01, 4.7499e-02, 1.6571e-03, -4.5327e-03, -2.7988e-03, 1.49e-03, 3.272e-04),
    10: (-70.934, -5.6604e-02, -3.664e-02, 1.8979e-02, 2.3806e-04, -3.8851e-03, -1.6816e-04, 6.7823e-04),
    11: (-3.3616, -6.0638e-02, 1.974e-02, -2.5857e-03, -1.3509e-03, 5.5473e-04, 3.711e-04, -1.3403e-04),
    12: (0.0, -3.4226e-02, 8.2288e-03, -6.6255e-04, 3.0662e-05, -1.2719e-06, -9.475e-08, 1.3314e-08),
    13: (-7.725, -3.2602e-02, 5.8697e-03, -7.7995e-04, 3.6465e-05, -1.8673e-07, -7.2413e-08, 1.1079e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314054B2/embodiment-1")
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
