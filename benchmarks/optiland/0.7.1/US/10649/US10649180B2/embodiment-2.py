"""US10649180B2/embodiment-2: miniature camera lens, 6 elements, 3.807 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.807 / 2.2
HALF_FIELD = 37.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.703, 0.24, (1.5352, 56.09)),
    (1.598, 0.066, None),
    (1.056, 0.3, (1.5935, 67)),
    (1.843, 0.256, None),  # 5
    (2.843, 0.23, (1.6713, 19.24)),
    (1.911, 0.237, None),
    (7.072, 0.833, (1.5352, 56.09)),
    (-2.131, 0.689, None),
    (-2.474, 0.4, (1.6613, 20.37)),  # 10
    (-4.539, 0.217, None),
    (1.094, 0.488, (1.5352, 56.09)),
    (0.891, 0.535, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6473, -2.4898e-02, 6.2437e-02, 2.0039e-02, 1.7741e-02, -1.7911e-01, 2.658e-01, -9.1193e-02),
    3: (-9.0407, -2.6239e-01, 2.6305e-01, 2.2307e-01, -5.2603e-01, 4.7977e-02, 5.8396e-01, -2.9182e-01),
    4: (0.019451, -4.3839e-01, 1.8262e-01, -2.0626e-01, -1.1358e-01, 1.0138e-01, 1.3999e-01, -1.7297e-01),
    5: (0.94916, 2.6154e-02, -3.0404e-01, 1.1871e-01, 4.8819e-03, -1.8566e-02, -4.2518e-02, 2.0951e-02),
    6: (-0.082275, -2.4233e-01, 1.5937e-01, 6.0559e-03, -1.8002e-02, -1.6804e-02, 9.9905e-04, 7.6933e-03),
    7: (-0.24488, -2.7435e-01, 2.0509e-01, -4.1575e-02, 3.3249e-04, -7.1625e-03, 8.6104e-04, 4.0255e-03),
    8: (-37.53, -2.2262e-02, -8.6731e-03, 4.008e-02, -9.7114e-03, -8.2651e-03, 1.6083e-03, 4.7458e-04),
    9: (-1.0664, -8.1031e-03, -6.6414e-03, 9.9125e-03, 1.5758e-03, 3.3534e-04, -2.3285e-04, -3.8323e-04),
    10: (-35.373, -3.0216e-02, 8.6075e-03, -3.7745e-05, 5.2522e-04, 2.0893e-05, -1.0602e-04, 1.8566e-05),
    11: (1.5685, 3.0913e-02, -1.4288e-02, 4.0062e-03, 1.641e-05, -1.2142e-05, -4.8737e-06, 0.0),
    12: (-4.916, -1.0125e-01, 1.6505e-02, -2.8522e-03, 1.6024e-04, 7.1087e-05, 1.1977e-05, -3.3736e-06),
    13: (-3.3409, -6.5218e-02, 1.455e-02, -2.225e-03, 1.2025e-04, 1.0064e-05, -1.1847e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10649180B2/embodiment-2")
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
