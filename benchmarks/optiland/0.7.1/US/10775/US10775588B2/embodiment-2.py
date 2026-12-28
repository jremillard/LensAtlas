"""US10775588B2/embodiment-2: miniature camera lens, 6 elements, 4.153 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.153 / 1.9
HALF_FIELD = 40.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.246, None),  # 1: stop
    (2.227, 0.325, (2.0747, 41.6)),
    (2.947, 0.183, None),
    (7.06, 0.498, (2.0054, 69.98)),
    (42.003, 0.033, None),  # 5
    (6.919, 0.215, (1.6613, 24.32)),
    (2.692, 0.228, None),
    (7.15, 0.476, (1.5077, 70)),
    (-12.776, 0.475, None),
    (-3.87, 0.535, (1.5078, 40)),  # 10
    (-6.362, 0.248, None),
    (1.38, 0.749, (1.5067, 40.04)),
    (1.237095, 0.553, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.549, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15343, -1.3532506e-02, 7.974285e-03, -1.1897358e-02, 1.4900877e-02, -9.635057e-03, 3.99818e-03, -1.016681e-03),
    3: (3.5532, -2.1623158e-02, -4.6633682e-02, 4.0250863e-02, 7.340693e-03, -1.2297593e-02, 3.780539e-03, -1.40239e-03),
    4: (7.0662, 2.1294461e-02, -3.7674795e-02, 4.920683e-03, 4.3649425e-02, -2.3415992e-02, -3.44967e-04, 4.6605e-04),
    5: (986.92, -6.0283e-03, 1.4983689e-02, -1.2748535e-01, 7.4212806e-02, 1.4697441e-02, -1.4703373e-02, 3.7764e-04),
    6: (16.894, -1.115662e-01, 6.111122e-03, -3.5003884e-02, -3.0797457e-02, 8.7143864e-02, -3.1160135e-02, 1.65883e-04),
    7: (-21.991, -1.6214011e-02, 4.7642116e-02, -1.2065217e-01, 1.9885068e-01, -1.2939581e-01, 3.2511634e-02, 4.89616e-04),
    8: (-146.54, -3.1741972e-02, -1.2080745e-02, 6.517323e-02, -5.8654869e-02, -2.18469e-04, 2.7598452e-02, -1.1273532e-02),
    9: (57.012, -5.982857e-03, -7.7271361e-02, 1.2659674e-01, -9.7634544e-02, 4.1792652e-02, -7.070618e-03, -9.66363e-05),
    10: (-26.811, 7.6776544e-02, -2.9799872e-01, 3.9830941e-01, -4.3706733e-01, 3.053999e-01, -1.1590206e-01, 1.8031789e-02),
    11: (10.672, -1.4847567e-01, 2.1234583e-01, -2.6220706e-01, 1.7465937e-01, -6.517777e-02, 1.27e-02, -9.69e-04),
    12: (-8.6677, -1.4847567e-01, 2.9136044e-02, -3.500602e-03, 2.76021e-05, 4.4e-05, 2.64e-06, -9.55e-07),
    13: (-5.3732, -1.2700307e-01, 1.6993576e-02, -2.708539e-03, 1.80775e-04, 2.3e-06, -7.41e-07, 1.19e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10775588B2/embodiment-2")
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
