"""US11106016B2/embodiment-2: miniature camera lens, 6 elements, 3.583 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.583 / 2.2
HALF_FIELD = 39.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.818, 0.215, (1.671, 19.243)),
    (1.332, 0.046, None),
    (1.543, 0.51, (1.545, 55.987)),
    (9.04, 0.142, None),  # 5
    (2.412, 0.243, (1.545, 55.987)),
    (3.957, 0.465, None),
    (-4.273, 0.346, (1.8, 42.225)),
    (-2.411, 0.385, None),
    (-0.761, 0.221, (1.808, 22.761)),  # 10
    (-1.07, 0.03, None),
    (1.586, 0.981, (1.535, 56.093)),
    (1.415, 0.807, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.8033, -1.0966e-01, 4.7352e-02, -7.5689e-02, -1.9697e-02, 5.747e-02, 1.0596e-01, -1.2444e-01),
    3: (-2.2065, -1.2894e-01, 2.0578e-01, -2.3639e-01, -2.5138e-01, 3.9547e-01, 4.7568e-01, -5.6118e-01),
    4: (0.84897, -1.6228e-01, 1.8039e-01, -2.2712e-01, -1.6484e-01, 1.7753e-01, 3.8404e-01, -3.1347e-01),
    5: (-109.16, -1.5828e-01, 7.2965e-02, -3.7663e-02, 3.3978e-02, -6.9011e-02, -1.3514e-01, 2.427e-01),
    6: (-2.4792, -1.9006e-01, -5.7367e-03, -8.505e-02, 9.0655e-02, 4.1456e-02, -2.4917e-01, 1.8365e-01),
    7: (-0.56758, -8.4365e-02, -1.1434e-01, -2.3683e-02, 1.0912e-01, -1.0202e-01, -6.2946e-02, 6.9147e-02),
    8: (0.0, -1.4625e-01, -2.3242e-03, -6.2399e-02, -2.5768e-02, 2.4512e-02, 4.5088e-02, -7.829e-04),
    9: (3.1556, -1.1591e-01, 2.2822e-02, 9.5673e-03, -2.0257e-02, 9.3299e-03, 1.3107e-02, 1.0229e-02),
    10: (-4.3376, -7.9437e-02, 4.8781e-03, -2.3275e-02, 1.135e-02, 8.145e-03, -7.6887e-03, -3.8074e-04),
    11: (-4.6745, 3.5298e-03, -2.351e-02, 3.1369e-03, 1.2872e-03, 2.581e-04, 2.5252e-04, -1.0955e-04),
    12: (-13.617, -1.199e-01, 1.8064e-02, 3.9663e-04, 1.1621e-04, -2.9604e-05, -1.7883e-05, 2.9443e-06),
    13: (-5.8373, -4.7577e-02, 1.0019e-02, -1.6781e-03, 1.1782e-04, -1.7347e-06, -4.3289e-07, 1.0361e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11106016B2/embodiment-2")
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
