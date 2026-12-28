"""US11885935B2/embodiment-3: miniature camera lens, 8 elements, 6.065 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.065 / 2.4
HALF_FIELD = 22.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.551, None),  # 1: stop
    (1.692, 0.757, (1.5444, 55.82)),
    (10.12, 0.053, None),
    (7.427, 0.27, (1.5444, 55.82)),
    (13.285, 0.089, None),  # 5
    (15.791, 0.22, (1.64, 23.54)),
    (2.73, 0.403, None),
    (8.826, 0.409, (1.5444, 55.82)),
    (12.302, 0.588, None),
    (-15.67, 0.34, (1.64, 23.54)),  # 10
    (-9.454, 0.056, None),
    (-12.086, 0.462, (1.64, 23.54)),
    (-9.733, 0.758, None),
    (-32.615, 0.25, (1.5444, 55.82)),
    (3.491, 0.199, None),  # 15
    (-38.738, 0.5, (1.64, 23.54)),
    (-33.895, 0.307, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.179, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10832, 4.6721e-03, -2.3658e-03, 1.0472e-02, -1.0745e-02, 5.3153e-03, 8.7824e-05, -5.4758e-04),
    3: (2.3455, -6.4322e-03, -4.4569e-03, -6.0839e-04, -2.1122e-04, 2.1323e-05, 1.4967e-04, 1.3038e-04),
    4: (-15.151, -8.8048e-03, -6.7679e-03, -4.0661e-03, 9.5069e-04, 1.8903e-03, 8.8455e-04, 6.0809e-05),
    5: (-477.97, -3.7999e-02, 1.2523e-02, 2.1154e-01, -3.4542e-01, 2.2833e-01, -6.1332e-02, 6.7264e-03),
    6: (-980.28, -1.0743e-01, 2.0128e-01, 1.4788e-01, -5.4951e-01, 4.7514e-01, -1.6874e-01, 1.9768e-02),
    7: (-2.0601, -6.8611e-02, 3.0259e-01, -9.7176e-02, -1.2388e-01, 1.0264e-01, 4.949e-03, -1.5912e-02),
    8: (-100.9, -3.0941e-02, 7.604e-02, 1.3322e-01, -2.2685e-01, 1.5168e-01, -4.305e-02, 1.3062e-03),
    9: (-135.38, -4.3526e-02, 5.7561e-02, 7.1548e-02, -1.3594e-01, 8.8121e-02, -1.5452e-02, -5.7438e-03),
    10: (31.448, -5.7386e-02, 3.7154e-03, -1.4087e-02, 3.1113e-03, -3.1169e-03, -5.6947e-03, 3.5128e-03),
    11: (23.915, -1.0332e-02, -1.4246e-02, 2.8886e-03, -3.6339e-03, -5.6199e-04, 6.4407e-04, 5.3771e-04),
    12: (63.557, -2.309e-02, 5.6772e-03, -6.7645e-04, 2.1137e-03, 4.1414e-04, 9.303e-05, -1.1399e-04),
    13: (32.505, -4.3545e-02, 7.9599e-03, 3.2929e-03, -8.6038e-04, 9.1487e-05, 7.4878e-05, -2.386e-05),
    14: (-489.01, -1.5748e-01, -3.2886e-02, 7.5919e-02, -3.4804e-02, 3.1006e-03, 1.587e-03, -2.8653e-04),
    15: (0.035165, -1.7411e-01, 2.8499e-02, 3.1525e-02, -2.7141e-02, 8.8888e-03, -1.3787e-03, 8.6404e-05),
    16: (264.85, -9.8923e-02, 9.41e-02, -4.9359e-02, 1.3962e-02, -2.3215e-03, 2.2556e-04, -9.6612e-06),
    17: (121.04, -9.0135e-02, 7.0602e-02, -3.1692e-02, 8.0365e-03, -1.1809e-03, 9.0904e-05, -2.4819e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11885935B2/embodiment-3")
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
