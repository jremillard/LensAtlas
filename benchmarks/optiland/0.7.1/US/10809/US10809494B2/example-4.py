"""US10809494B2/example-4: miniature camera lens, 5 elements, 5.54 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.54 / 2.15
HALF_FIELD = 22.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.795, None),  # 1: stop
    (1.4113, 1.0527, (1.544, 55.86)),
    (-64.265, 0.2628, None),
    (-3.9941, 0.2225, (1.661, 20.37)),
    (3.7286, 0.2182, None),  # 5
    (5.448, 0.2577, (1.661, 20.37)),
    (9.1432, 1.1014, None),
    (-3.5669, 0.3305, (1.544, 55.86)),
    (-54.1212, 0.1004, None),
    (-52.2408, 0.6653, (1.661, 20.37)),  # 10
    (-8.4265, 0.1, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.6707, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.430144e-03, -5.385009e-03, 1.170417e-02, -1.018934e-02, 3.000705e-03, 0.0, 0.0),
    3: (0.0, 8.924638e-02, -3.766936e-02, -1.79072e-02, 3.700499e-02, -1.340532e-02, 0.0, 0.0),
    4: (0.0, 3.116414e-01, -4.334775e-01, 4.098565e-01, -2.358896e-01, 2.729725e-01, -3.069008e-01, 1.232619e-01),
    5: (0.0, 2.221285e-01, -9.047098e-01, 4.86138e+00, -1.916294e+01, 4.444948e+01, -5.292252e+01, 2.568024e+01),
    6: (0.0, -1.610874e-01, -4.166531e-01, 3.021672e+00, -1.1526e+01, 2.479192e+01, -2.747868e+01, 1.241259e+01),
    7: (0.0, -5.299219e-02, 6.263363e-04, 4.710055e-01, -1.396879e+00, 2.637947e+00, -2.53e+00, 9.621729e-01),
    8: (0.0, 1.603897e-02, -1.192005e-01, 1.467499e-01, -7.789109e-02, 2.200849e-02, -3.176635e-03, 1.814586e-04),
    9: (0.0, 1.258225e-01, -2.019386e-01, 1.21866e-01, -3.890232e-02, 7.06808e-03, -8.902697e-04, 7.714677e-05),
    10: (0.0, 5.691534e-02, -4.074627e-02, -2.030598e-02, 2.919646e-02, -1.17425e-02, 2.094071e-03, -1.419205e-04),
    11: (0.0, -4.341982e-02, 2.009667e-02, -6.464951e-03, -1.960265e-03, 1.918933e-03, -4.488955e-04, 3.522503e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10809494B2/example-4")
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
