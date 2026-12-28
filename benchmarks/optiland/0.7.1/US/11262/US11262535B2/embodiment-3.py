"""US11262535B2/embodiment-3: miniature camera lens, 6 elements, 3.64 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.64 / 1.79
HALF_FIELD = 36.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.248, None),  # 1: stop
    (2.036, 0.57, (1.5444, 55.82)),
    (2.885, 0.298, None),
    (63.075, 0.22, (1.67, 19.39)),
    (3.709, 0.038, None),  # 5
    (2.724, 0.716, (1.5444, 55.82)),
    (-6.39, 0.101, None),
    (1.981, 0.347, (1.615, 25.92)),
    (2.447, 0.666, None),
    (4.249, 0.726, (1.5444, 55.82)),  # 10
    (4.918, 0.569, None),
    (2.534, 0.296, (1.5346, 55.69)),
    (1.31, 0.419, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.003, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.07707, -6.9289e-03, 3.6488e-03, -2.0977e-03, -1.8398e-02, 5.8818e-02, -7.9826e-02, 5.848e-02, -2.1292e-02, 2.9521e-03),
    3: (4.3448, -3.3102e-02, -9.4475e-02, 5.3177e-01, -2.0209e+00, 4.4577e+00, -5.9164e+00, 4.6137e+00, -1.9321e+00, 3.3348e-01),
    4: (2.96, -1.1865e-01, 1.4576e-01, -4.832e-01, 9.4881e-01, -1.177e+00, 8.8128e-01, -3.7406e-01, 8.24e-02, -7.3308e-03),
    5: (2.1405, -2.8604e-01, 7.5255e-01, -2.1733e+00, 4.7403e+00, -7.3323e+00, 7.7049e+00, -5.1993e+00, 2.0237e+00, -3.4365e-01),
    6: (2.919, -2.8239e-01, 6.9228e-01, -1.8777e+00, 3.7913e+00, -5.4544e+00, 5.2996e+00, -3.2866e+00, 1.1664e+00, -1.7866e-01),
    7: (21.653, -2.9317e-01, 4.5413e-01, -4.7216e-01, 1.0407e-01, 4.8415e-01, -7.8158e-01, 5.784e-01, -2.2102e-01, 3.5283e-02),
    8: (-0.20443, -2.1908e-01, 3.2969e-01, -3.6446e-01, 2.9744e-01, -1.8114e-01, 7.8667e-02, -2.2719e-02, 3.9103e-03, -3.0553e-04),
    9: (0.46247, 1.2171e-02, -8.9261e-02, 1.9902e-01, -2.3467e-01, 1.6852e-01, -7.7495e-02, 2.2227e-02, -3.5715e-03, 2.3942e-04),
    10: (-56.14, 6.7296e-02, -1.2935e-01, 1.2012e-01, -8.7225e-02, 4.2393e-02, -1.3032e-02, 2.3277e-03, -2.1713e-04, 8.145e-06),
    11: (1.9266, 2.7739e-02, -4.0256e-02, 2.319e-02, -1.0012e-02, 3.0336e-03, -5.9754e-04, 7.0595e-05, -4.4097e-06, 1.0528e-07),
    12: (-0.64091, -2.2491e-01, 7.2678e-02, -2.9679e-03, -4.8309e-03, 1.6831e-03, -2.8138e-04, 2.6482e-05, -1.3422e-06, 2.8507e-08),
    13: (-0.89097, -2.4652e-01, 1.1001e-01, -3.7586e-02, 9.1418e-03, -1.5402e-03, 1.7206e-04, -1.1935e-05, 4.5946e-07, -7.4549e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262535B2/embodiment-3")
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
