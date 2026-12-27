"""US9341823B2/example-3: miniature camera lens, 5 elements, 2.868 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.868 / 2.41
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (0.992, 0.44, (1.544, 55.57)),
    (-99.0, 0.04, None),
    (-5.348, 0.21, (1.639, 23.25)),
    (5.129, 0.302, None),  # 5
    (-8.3, 0.251, (1.535, 55.66)),
    (-14.673, 0.251, None),
    (-2.888, 0.316, (1.639, 23.25)),
    (-3.545, 0.048, None),
    (1.17, 0.501, (1.535, 55.66)),  # 10
    (0.901, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.374e-02, 2.73e-01, -1.783e+00, 3.586e+00, -4.291e+00, -4.355e+00, 0.0),
    3: (0.0, 5.2e-03, -1.981e+00, 1.222e+01, -4.218e+01, 6.013e+01, -2.592e+01, 0.0),
    4: (-278.6, 1.103e-01, -1.097e+00, 1.106e+01, -4.183e+01, 6.352e+01, -2.292e+01, 0.0),
    5: (52.87, 2.695e-01, 8.808e-01, -3.739e+00, 1.399e+01, -3.13e+01, 3.811e+01, 0.0),
    6: (0.0, -2.11e-01, 1.98e-02, -1.044e+01, 7.813e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 1.949e-01, -2.366e+00, 3.382e+00, 5.673e+00, -2.508e+01, 3.183e+01, -1.423e+01),
    8: (-7.637, 1.413e+00, -5.208e+00, 1.058e+01, -1.629e+01, 1.683e+01, -1.029e+01, 2.704e+00),
    9: (4.099, 8.432e-01, -2.067e+00, 2.39e+00, -1.756e+00, 7.865e-01, -1.801e-01, 1.317e-02),
    10: (-4.803, -6.617e-01, 4.509e-01, -1.868e-01, 9.543e-02, -4.513e-02, 1.161e-02, -1.159e-03),
    11: (-5.518, -3.569e-01, 2.811e-01, -1.986e-01, 1.103e-01, -4.099e-02, 8.267e-03, -6.576e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-3")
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
