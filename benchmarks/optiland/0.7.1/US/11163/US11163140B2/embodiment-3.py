"""US11163140B2/embodiment-3: miniature camera lens, 7 elements, 5.644 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.644 / 1.9
HALF_FIELD = 34.745

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.58, 0.754, (1.5439, 55.95)),
    (3.498, 0.194, None),
    (3.615, 0.595, (1.5439, 55.95)),
    (-8.609, 0.055, None),  # 5
    (8.84, 0.23, (1.6713, 19.24)),
    (4.053, 0.927, None),
    (-5.941, 0.318, (1.6713, 19.24)),
    (11.213, 0.035, None),
    (7.118, 0.54, (2.154, 17.15)),  # 10
    (47.293, 0.342, None),
    (3.627, 0.598, (1.5672, 37.49)),
    (3.089, 0.128, None),
    (4.431, 0.541, (2.154, 17.15)),
    (3.624, 0.104, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 1.231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.2332e-02, -4.453e-03, -4.2618e-04, -4.2147e-04, -7.3574e-05, 1.3683e-05, 8.1469e-06),
    3: (0.0, -3.2611e-02, -8.7001e-03, 4.2313e-04, -1.3291e-04, 4.977e-04, -1.6871e-04, 1.1431e-05),
    4: (0.0, -2.8884e-02, -4.1956e-03, 1.7057e-03, 2.1063e-03, -3.7903e-04, 6.7374e-06, -2.7942e-05),
    5: (0.0, -1.5844e-02, 2.6069e-03, 1.9435e-03, -1.3382e-04, 1.0771e-04, 3.2614e-05, -3.72e-05),
    6: (0.0, 7.6393e-03, -1.3679e-02, 5.0372e-03, -5.122e-03, 3.0455e-03, -5.9077e-04, 3.6917e-05),
    7: (0.0, 1.795e-02, -2.2025e-02, 1.341e-02, -1.2848e-02, 7.1815e-03, -1.7585e-03, 1.8473e-04),
    8: (0.0, -7.8059e-02, 1.1904e-01, -9.5771e-02, 5.543e-02, -2.3016e-02, 5.622e-03, -5.8975e-04),
    9: (0.0, -2.3344e-01, 2.7341e-01, -2.3592e-01, 1.3236e-01, -4.587e-02, 8.7246e-03, -6.7884e-04),
    10: (0.0, -6.2063e-02, 8.7481e-02, -9.4509e-02, 5.2905e-02, -1.7825e-02, 3.2886e-03, -2.6085e-04),
    11: (0.0, 1.0883e-02, 3.4172e-03, -1.329e-02, 6.4147e-03, -1.4618e-03, 1.7084e-04, -8.2815e-06),
    12: (-0.26687, -8.3115e-02, -4.543e-03, 1.6968e-03, 1.7047e-03, -6.3254e-04, 8.3612e-05, -4.0746e-06),
    13: (0.0, -3.5751e-02, -1.816e-02, 7.7248e-03, -1.2285e-03, 6.6442e-05, 2.2587e-06, -2.6765e-07),
    14: (0.0, -7.2412e-02, 1.9599e-02, -3.7352e-03, 4.3439e-04, -2.8245e-05, 9.2003e-07, -1.1557e-08),
    15: (0.0, -8.9667e-02, 2.8348e-02, -6.4525e-03, 9.1482e-04, -7.8434e-05, 3.7436e-06, -7.7015e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11163140B2/embodiment-3")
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
