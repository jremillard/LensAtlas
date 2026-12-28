"""US10613298B2/embodiment-2: miniature camera lens, 6 elements, 4.356 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.356 / 2.2
HALF_FIELD = 41.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (2.016, 0.453, (1.713, 53.87)),
    (7.493, 0.056, None),
    (8.368, 0.3, (1.6448, 22.44)),
    (3.532, 0.35, None),  # 5
    (-58.906, 0.732, (1.5439, 55.95)),
    (-4.598, 0.277, None),
    (-4.559, 0.383, (1.6355, 23.97)),
    (-18.049, 0.363, None),
    (2.721, 0.593, (1.5352, 56.12)),  # 10
    (-16.978, 0.689, None),
    (-1.43, 0.276, (1.741, 52.64)),
    (-5.91, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.72179, -2.4329e-03, -2.9906e-03, -2.8769e-02, -5.7392e-03, -6.126e-03, 1.1516e-02, -1.0909e-02),
    3: (5.9769, -1.3113e-01, 8.5185e-02, -4.0356e-02, -3.256e-02, 1.4198e-02, 7.52e-03, -7.1939e-03),
    4: (35.036, -1.4588e-01, 1.9364e-01, -6.0818e-02, -2.9803e-02, 1.9458e-02, 1.8208e-02, -1.379e-02),
    5: (5.8278, -2.9337e-02, 7.4326e-02, -2.8696e-02, 1.9901e-02, -3.5284e-02, 4.5335e-02, -1.6734e-02),
    6: (0.0, -6.6543e-02, -1.2319e-02, -1.6934e-02, -1.0999e-02, 3.4922e-02, -1.6732e-02, 1.7462e-02),
    7: (-38.074, -8.3717e-02, -1.6581e-02, 1.2936e-02, 6.6004e-03, -1.3751e-02, 9.0856e-03, -1.0641e-03),
    8: (-69.799, -1.2523e-01, 7.2408e-02, -1.3278e-02, -4.7379e-04, 2.3239e-03, -1.295e-03, 1.1792e-04),
    9: (-209.98, -1.1833e-01, 5.9504e-02, -1.452e-03, -2.1688e-03, -3.2019e-04, 1.1657e-04, 1.2967e-08),
    10: (-4.1724, -6.3252e-02, 5.2063e-03, -1.0007e-03, -9.6328e-04, 6.4409e-04, -1.8518e-04, 1.5536e-05),
    11: (0.0, 2.8e-02, -2.9678e-02, 9.0821e-03, -1.5786e-03, 1.6933e-04, -1.6568e-05, 1.1245e-06),
    12: (-1.7293, 2.2064e-02, -1.57e-02, 5.8183e-03, -9.9006e-04, 8.9662e-05, -4.2323e-06, 8.3154e-08),
    13: (-12.73, 5.5996e-03, -8.2012e-03, 2.658e-03, -5.1154e-04, 5.2714e-05, -2.6587e-06, 5.9484e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10613298B2/embodiment-2")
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
