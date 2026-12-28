"""US12164085B2/table-1: miniature camera lens, 5 elements, 3.579 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.579 / 2.23
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.195, None),  # 1: stop
    (1.313, 0.6, (1.5444, 55.82)),
    (7.807, 0.033, None),
    (10.406, 0.292, (1.661, 20.53)),
    (3.406, 0.338, None),  # 5
    (-8.18, 0.484, (1.5444, 55.82)),
    (-17.467, 0.404, None),
    (7.657, 0.427, (1.5444, 55.82)),
    (-1.965, 0.303, None),
    (-8.106, 0.332, (1.5346, 55.69)),  # 10
    (1.342, 0.429, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.288, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.19212, -4.4166e-02, 3.8073e-01, -3.6658e+00, 2.0361e+01, -7.1447e+01, 1.568e+02, -2.0922e+02, 1.5488e+02, -4.8858e+01),
    3: (-67.958, -2.9083e-01, 4.9232e-01, -1.6367e+00, 1.6107e+01, -8.4388e+01, 2.3385e+02, -3.6874e+02, 3.1555e+02, -1.1446e+02),
    4: (13.335, -2.5435e-01, 4.8103e-01, 1.958e-01, 4.0139e+00, -3.8251e+01, 1.2532e+02, -2.1249e+02, 1.8986e+02, -7.1321e+01),
    5: (-22.352, 3.9484e-02, 7.4781e-01, -6.4296e+00, 4.8456e+01, -2.2186e+02, 6.1476e+02, -1.0099e+03, 9.0773e+02, -3.4428e+02),
    6: (31.521, -2.3349e-01, 3.1606e-01, -3.2649e+00, 2.1943e+01, -8.6869e+01, 2.0622e+02, -2.9016e+02, 2.2449e+02, -7.3966e+01),
    7: (99.003, -1.8347e-01, -2.5618e-02, -9.3224e-02, 1.1885e+00, -3.5883e+00, 5.7101e+00, -5.1294e+00, 2.4962e+00, -5.149e-01),
    8: (-43.895, 1.7139e-01, -6.1064e-01, 1.3465e+00, -2.1215e+00, 2.178e+00, -1.4596e+00, 6.0751e-01, -1.4002e-01, 1.3516e-02),
    9: (0.097255, 4.4084e-01, -8.4651e-01, 1.3323e+00, -1.3388e+00, 8.3874e-01, -3.298e-01, 7.9531e-02, -1.0772e-02, 6.2873e-04),
    10: (12.747, -1.744e-01, -2.8462e-01, 6.7051e-01, -5.4248e-01, 2.4214e-01, -6.5632e-02, 1.0814e-02, -1.0012e-03, 4.0109e-05),
    11: (-7.9285, -1.8527e-01, 7.4058e-02, 1.6928e-02, -3.4654e-02, 1.7986e-02, -5.0724e-03, 8.3667e-04, -7.5625e-05, 2.8883e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12164085B2/table-1")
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
