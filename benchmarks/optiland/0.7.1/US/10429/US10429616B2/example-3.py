"""US10429616B2/example-3: miniature camera lens, 5 elements, 3.9 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.9 / 2.25
HALF_FIELD = 39.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.235, None),  # 1: stop
    (1.5246, 0.544, (1.544, 55.86)),
    (5.4851, 0.04, None),
    (3.434, 0.24, (1.65, 21.54)),
    (2.136, 0.334, None),  # 5
    (10.7676, 0.457, (1.535, 55.66)),
    (-200.0, 0.424, None),
    (-4.724, 0.597, (1.535, 55.66)),
    (-1.1703, 0.166, None),
    (-7.7275, 0.7, (1.535, 55.66)),  # 10
    (1.3457, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.43653, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 5.965788e-03, -4.259745e-02, 9.262561e-02, -8.437085e-02, 0.0, 0.0, 0.0),
    3: (0.0, -3.904468e-01, 9.961244e-01, -1.222717e+00, 5.116779e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.76913e-01, 1.263878e+00, -1.534201e+00, 6.859739e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.770315e-01, 5.335076e-01, -5.708824e-01, 2.867518e-01, 0.0, 0.0, 0.0),
    6: (0.0, -1.398482e-01, 3.408424e-02, -5.77223e-03, -1.027615e-02, 5.290532e-02, 0.0, 0.0),
    7: (0.0, -7.015717e-02, -1.179972e-01, 1.615642e-01, -1.475939e-01, 6.936953e-02, 0.0, 0.0),
    8: (0.0, 8.929992e-02, -2.25259e-01, 3.181359e-01, -3.788393e-01, 2.790644e-01, -1.105173e-01, 1.786434e-02),
    9: (-5.97516, -1.517063e-01, 2.440136e-01, -2.965473e-01, 2.409682e-01, -1.072198e-01, 2.374075e-02, -2.066682e-03),
    10: (0.0, -1.35822e-01, 2.173619e-02, 2.875281e-02, -1.360741e-02, 2.274175e-03, -1.28465e-04, -1.148335e-06),
    11: (-7.953296, -8.954259e-02, 3.89407e-02, -1.317083e-02, 2.993411e-03, -4.431562e-04, 3.755446e-05, -1.339408e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10429616B2/example-3")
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
