"""US10712535B2/embodiment-2: miniature camera lens, 6 elements, 4.131 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.131 / 2.2
HALF_FIELD = 43.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (2.032, 0.411, (1.5891, 61.14)),
    (5.509, 0.04, None),
    (3.405, 0.215, (1.8929, 20.36)),
    (3.097, 0.336, None),  # 5
    (-4.368, 0.21, (1.6713, 19.24)),
    (-13.977, 0.118, None),
    (6.343, 0.465, (1.5352, 56.09)),
    (-21.671, 0.769, None),
    (21.316, 0.726, (1.5352, 56.09)),  # 10
    (-1.818, 0.761, None),
    (-1.653, 0.25, (1.5352, 56.09)),
    (4.557, 0.197, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.31793, 4.6226e-03, 4.608e-03, -1.4752e-02, 1.4295e-02, 1.9286e-03, -8.1388e-03, 4.3155e-03),
    3: (-76.906, -9.2274e-03, -8.8567e-03, 2.2315e-02, 1.1505e-02, -1.4887e-03, -1.1121e-02, 6.8204e-03),
    4: (-13.255, -3.7778e-02, -9.6933e-03, 2.8147e-02, 1.6832e-02, -4.393e-03, -8.2747e-03, 1.5223e-03),
    5: (0.39951, -4.4799e-02, -3.0923e-02, 1.3607e-02, 1.393e-02, -1.4886e-03, -8.1695e-03, 5.1519e-03),
    6: (13.521, 2.7501e-03, -6.3969e-04, -6.6864e-03, -9.7799e-05, -1.7114e-03, 1.4481e-03, 1.2773e-02),
    7: (96.57, -3.1071e-02, 5.5489e-02, 1.4594e-02, -1.3432e-02, -6.7206e-05, -1.7422e-04, 1.7845e-03),
    8: (-22.007, -1.0114e-01, 4.5554e-02, 2.7391e-05, -1.1062e-03, -1.5252e-04, -2.5074e-04, 1.0692e-04),
    9: (224.36, -6.0718e-02, 9.19e-04, -5.1357e-03, 4.4173e-03, 9.018e-05, -1.6896e-04, 1.7389e-04),
    10: (71.723, -3.2142e-02, 1.1907e-02, -3.2913e-03, -5.5462e-05, 6.5138e-05, 1.8835e-05, -3.4815e-06),
    11: (-0.63456, 2.5581e-02, 5.8298e-03, -6.2298e-04, 1.2833e-06, -8.4605e-09, 0.0, 0.0),
    12: (-3.3338, -2.7088e-02, 5.1597e-03, 1.5422e-04, -5.8621e-05, 1.5716e-06, 0.0, 0.0),
    13: (0.76003, -3.4855e-02, 3.3184e-03, -1.7372e-04, 7.7105e-06, -5.9872e-06, 8.2866e-07, -3.3493e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712535B2/embodiment-2")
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
