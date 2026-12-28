"""US10698183B2/table-6: wide-angle lens, 7 elements, 4.958 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.958 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.257, 1.994, (1.77377, 47.2)),  # 1
    (2.732, 2.689, None),
    (-5.319, 2.345, (1.95375, 32.3)),
    (-7.257, -0.246, None),
    (INF, 1.455, None),  # 5: stop
    (1209.481, 4.003, (1.90366, 31.3)),
    (-15.648, 0.105, None),
    (INF, 0.828, None),
    (8.942, 4.003, (1.4971, 81.6)),
    (-10.203, 0.105, None),  # 10
    (-101.914, 0.632, (1.84666, 23.8)),
    (8.111, 3.698, (1.4971, 81.6)),
    (-11.646, -0.673, None),
    (INF, 1.919, None),
    (9.081, 2.267, (1.55332, 71.7)),  # 15
    (14.492, 3.907, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1975, -1.95794e-03, -2.59403e-05, 2.86594e-06, -7.64117e-08, 6.77581e-10),
    2: (-0.6714, -2.68881e-03, -6.9974e-05, 3.64073e-05, -4.75724e-06, 3.99783e-07),
    9: (0.0, -1.19557e-04, 6.14423e-06, 7.61944e-07, -3.46679e-08, 7.48091e-10),
    10: (0.0, 5.0746e-04, 1.65691e-05, 2.89317e-07, -8.17899e-09, 5.1057e-10),
    15: (0.0, -1.06898e-03, 2.44815e-05, -1.50059e-06, 5.78279e-08, -7.12154e-10),
    16: (0.0, -2.02213e-03, 4.43963e-05, -1.63109e-06, 6.26059e-08, -7.86905e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-6")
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
