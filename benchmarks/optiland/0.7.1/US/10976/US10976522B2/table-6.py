"""US10976522B2/table-6: wide-angle lens, 6 elements, 9.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.5 / 2.8
HALF_FIELD = 47.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.254, 6.554, (1.55332, 71.7)),  # 1
    (4.576, 1.62, None),
    (30.772, 1.995, (1.82115, 24.1)),
    (13.328, 4.929, None),
    (INF, 0.218, None),  # 5: stop
    (5.578, 1.862, (1.55332, 71.7)),
    (-12.347, 0.1, None),
    (24.394, 1.578, (1.55032, 75.5)),
    (-24.394, 0.7, (1.80518, 25.5)),
    (9.091, 0.1, None),  # 10
    (6.143, 2.843, (1.55332, 71.7)),
    (-7.065, 2.055, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, 1.19311e-04, -9.26126e-05, 0.0, 1.133e-06, 0.0, -1.26591e-06, 0.0, 5.48933e-08, 0.0, -1.11127e-09, 0.0, 8.96002e-12, 0.0, 1.40249e-14, 0.0, -4.01686e-16),
    2: (-1.0, 3.66659e-04, -2.562e-04, 0.0, -1.40492e-04, 0.0, -1.46788e-06, 0.0, 3.3704e-06, 0.0, -2.86379e-07, 0.0, 7.05873e-09, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 5.57175e-03, 0.0, -7.21704e-04, 0.0, 7.07813e-05, 0.0, -3.96059e-06, 0.0, 8.81697e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 5.7573e-03, 0.0, -1.2175e-03, 0.0, 1.28033e-04, 0.0, -7.58125e-06, 0.0, 1.92122e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -5.82839e-04, 0.0, -8.963e-04, 0.0, 7.20495e-04, 0.0, -2.60024e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, 1.59966e-03, 0.0, 5.9305e-04, 0.0, -7.91491e-05, 0.0, -2.12089e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, -1.76491e-03, 0.0, 2.58565e-04, 0.0, -2.52931e-05, 0.0, 3.68661e-06, 0.0, -2.82535e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.87823e-02, 0.0, 4.18767e-03, 0.0, -6.00738e-04, 0.0, 5.23804e-05, 0.0, -1.87315e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
