"""US10976522B2/table-41: wide-angle lens, 5 elements, 8 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8 / 2.81
HALF_FIELD = 47.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.45, 2.961, (1.58313, 59.5)),  # 1
    (5.666, 2.762, None),
    (316.697, 4.034, (1.68893, 31.2)),
    (9.448, 4.356, None),
    (INF, 1.025, None),  # 5: stop
    (INF, 0.405, None),
    (6.156, 2.009, (1.55332, 71.7)),
    (-5.677, 1.511, None),
    (11.6, 0.7, (1.94595, 18)),
    (5.554, 0.266, None),  # 10
    (9.201, 2.47, (1.55332, 71.7)),
    (-11.24, 2.0, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    1: (-1.0, -2.89298e-03, 9.50491e-04, 0.0, -1.24181e-05, 0.0, -1.73384e-06, 0.0, 8.47286e-08, 0.0, -2.01585e-09, 0.0, 2.05276e-11, 0.0, 2.50203e-14, 0.0, -1.28769e-15),
    2: (-1.0, -5.54668e-03, 2.87774e-03, 0.0, 2.67249e-05, 0.0, -1.4617e-05, 0.0, 1.43244e-06, 0.0, -5.65306e-08, 0.0, 7.85141e-10, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 2.63174e-03, 0.0, -1.13023e-04, 0.0, 3.3921e-06, 0.0, -7.44324e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 8.27717e-04, 0.0, -2.76696e-04, 0.0, 1.45274e-05, 0.0, -3.38235e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0, -2.90329e-03, 0.0, -1.79388e-04, 0.0, -9.01462e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.0, 1.81098e-03, 0.0, -2.28901e-04, 0.0, -2.47345e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 1.13985e-04, 0.0, 9.68772e-04, 0.0, -2.27813e-04, 0.0, 2.44565e-05, 0.0, -1.04221e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, -1.89986e-02, 0.0, 4.26755e-03, 0.0, -5.50878e-04, 0.0, 3.97413e-05, 0.0, -1.20401e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-41")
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
