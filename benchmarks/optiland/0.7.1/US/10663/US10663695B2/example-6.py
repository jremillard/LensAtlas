"""US10663695B2/example-6: miniature camera lens, 6 elements, 3.93 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.93 / 1.7
HALF_FIELD = 39.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4479, None),  # 1: stop
    (1.5581, 0.6843, (1.497, 81.56)),
    (4.9704, 0.054, None),
    (2.6119, 0.2568, (1.661, 20.37)),
    (2.392, 0.4992, None),  # 5
    (-64.7029, 0.2321, (1.661, 20.37)),
    (18.3177, 0.0376, None),
    (-5.5061, 1.1327, (1.535, 55.66)),
    (-1.3844, 0.02, None),
    (5.5299, 0.35, (1.614, 25.58)),  # 10
    (3.2266, 0.2881, None),
    (5.6973, 0.393, (1.535, 55.66)),
    (1.3515, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.3924, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.576577e-04, 7.597136e-03, 4.878714e-02, -1.577285e-01, 2.124231e-01, -1.33106e-01, 3.225283e-02),
    3: (0.0, -8.612158e-02, 1.067812e-01, 1.950668e-02, -3.03371e-01, 4.85657e-01, -3.528775e-01, 1.03786e-01),
    4: (0.0, -1.128938e-01, 1.748749e-01, -2.504269e-01, 2.207419e-01, -5.959169e-02, -7.148393e-02, 5.693187e-02),
    5: (0.0, -1.265846e-02, -9.918292e-02, 5.143221e-01, -1.369087e+00, 2.015918e+00, -1.6025e+00, 5.329208e-01),
    6: (0.0, -1.656441e-01, -1.365393e-01, 7.598084e-02, 4.381539e-04, -2.747268e-01, 4.115225e-02, 1.616786e-01),
    7: (0.0, -1.525781e-01, 8.718087e-02, -3.461927e-01, 5.95141e-01, -6.148588e-01, 3.369072e-01, -6.152292e-02),
    8: (0.0, -1.040185e-02, 7.032637e-02, -1.304021e-01, 1.820369e-01, -1.261264e-01, 4.102473e-02, -5.224471e-03),
    9: (-6.862341, -2.17905e-01, 1.542568e-01, -9.560601e-02, 5.808862e-02, -1.663503e-02, 1.151643e-03, 1.226775e-04),
    10: (-1.0, 3.686707e-02, -2.864858e-01, 2.846573e-01, -1.617493e-01, 4.978304e-02, -7.474335e-03, 4.29733e-04),
    11: (-1.0, -6.730511e-03, -1.998678e-01, 1.796475e-01, -8.715998e-02, 2.496474e-02, -3.901785e-03, 2.549957e-04),
    12: (0.0, -4.414291e-01, 2.859566e-01, -9.28349e-02, 1.772127e-02, -2.015461e-03, 1.26866e-04, -3.416146e-06),
    13: (-7.995719, -2.16028e-01, 1.345931e-01, -4.506725e-02, 8.691762e-03, -9.665006e-04, 5.80006e-05, -1.467137e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663695B2/example-6")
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
