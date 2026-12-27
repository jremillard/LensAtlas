"""US9341823B2/example-8: miniature camera lens, 5 elements, 2.949 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.949 / 2.43
HALF_FIELD = 37.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.018, 0.438, (1.544, 55.57)),
    (5.93, 0.031, None),
    (95.0, 0.21, (1.635, 23.97)),
    (4.866, 0.318, None),  # 5
    (-5.968, 0.25, (1.614, 25.58)),
    (-8.677, 0.246, None),
    (-3.085, 0.278, (1.614, 25.58)),
    (-6.702, 0.095, None),
    (1.24, 0.585, (1.535, 55.66)),  # 10
    (1.102, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.969e-02, 2.309e-01, -1.87e+00, 4.287e+00, -4.18e+00, -4.355e+00, 0.0),
    3: (0.0, -7.269e-02, -2.043e+00, 1.197e+01, -4.139e+01, 6.007e+01, -2.533e+01, 0.0),
    4: (0.0, 9.271e-02, -1.213e+00, 1.095e+01, -4.177e+01, 6.389e+01, -2.31e+01, 0.0),
    5: (56.27, 1.289e-01, 8.378e-01, -2.463e+00, 1.023e+01, -3.111e+01, 3.811e+01, 0.0),
    6: (0.0, -1.513e-01, -7.55e-02, -1.04e+01, 7.846e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.557e-01, -2.342e+00, 3.369e+00, 5.58e+00, -2.491e+01, 3.181e+01, -1.42e+01),
    8: (0.3318, 1.474e+00, -5.303e+00, 1.066e+01, -1.642e+01, 1.74e+01, -1.098e+01, 2.962e+00),
    9: (16.73, 7.663e-01, -2.023e+00, 2.397e+00, -1.747e+00, 7.842e-01, -1.833e-01, 1.274e-02),
    10: (-2.337, -6.643e-01, 4.459e-01, -1.871e-01, 9.453e-02, -4.483e-02, 1.17e-02, -1.185e-03),
    11: (-4.193, -3.499e-01, 2.763e-01, -1.983e-01, 1.107e-01, -4.099e-02, 8.271e-03, -6.698e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-8")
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
