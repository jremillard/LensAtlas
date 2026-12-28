"""US10353181B1/embodiment-1: miniature camera lens, 6 elements, 3.805 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.1
HALF_FIELD = 38.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.678, 0.24, (1.7174, 29.5)),
    (1.945, 0.047, None),
    (1.772, 0.62, (1.5445, 55.99)),
    (-8.598, 0.654, None),  # 5
    (-5.391, 0.483, (1.651, 21.51)),
    (15.138, 0.174, None),
    (-2.49, 0.525, (1.5352, 56.09)),
    (-1.552, 0.03, None),
    (4.0, 0.77, (1.5352, 56.09)),  # 10
    (-3.287, 0.529, None),
    (-1.818, 0.25, (1.713, 53.94)),
    (5.554, 0.164, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.8698, -1.5486e-03, -2.9994e-02, -3.4203e-02, 4.3151e-02, 2.9088e-02, -8.8856e-02, 4.6556e-02),
    3: (-4.9188, 8.9236e-03, -2.7687e-02, -7.1484e-02, 1.0373e-01, -3.7502e-02, -2.2512e-02, 1.7338e-02),
    4: (-2.7524, 5.5065e-02, -4.4873e-05, -3.1165e-02, 4.0508e-02, -6.6219e-03, -8.2856e-03, 2.0847e-03),
    5: (-3.4727, -3.0432e-02, 4.1727e-04, 2.8682e-02, -3.65e-02, 3.2442e-02, -1.8928e-02, 3.0733e-03),
    6: (0.0, -1.818e-01, 5.4788e-03, 4.246e-02, -7.8282e-02, 9.8914e-03, 6.8416e-02, -4.1643e-02),
    7: (0.0, -1.3961e-01, 4.7302e-02, -1.2792e-02, 3.9915e-03, 2.747e-03, -1.3972e-03, 3.2924e-04),
    8: (1.8318, 4.9528e-02, -1.48e-02, 1.8125e-02, 1.3983e-03, -1.796e-03, -1.9587e-04, 3.9285e-04),
    9: (-2.7486, -4.5471e-02, 1.0553e-02, 5.6863e-03, -1.4364e-03, -1.4541e-04, 2.9786e-04, -3.0112e-05),
    10: (0.35031, -2.9323e-02, 3.0495e-03, 6.4844e-04, -3.3702e-04, -4.1834e-05, 8.6652e-06, -3.3617e-07),
    11: (0.0, 1.3047e-02, 3.6668e-03, 1.9437e-04, -1.3873e-04, -4.3145e-05, -1.4472e-06, 1.7401e-06),
    12: (-4.1517, -3.5595e-02, 4.9524e-03, 6.3541e-04, -7.2256e-05, -1.0687e-05, -1.0791e-06, 5.431e-07),
    13: (-2.6038, -3.0856e-02, 3.285e-03, -5.9104e-05, -1.6169e-05, -1.9702e-06, 6.4743e-08, 2.318e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10353181B1/embodiment-1")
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
