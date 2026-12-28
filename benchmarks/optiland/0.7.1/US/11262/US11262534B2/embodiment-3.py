"""US11262534B2/embodiment-3: miniature camera lens, 6 elements, 3.544 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.544 / 2.4
HALF_FIELD = 41.815

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.089, None),  # 1: stop
    (2.001, 0.273, (1.5439, 55.95)),
    (2.67, 0.032, None),
    (1.948, 0.423, (1.5439, 55.95)),
    (11.457, 0.149, None),  # 5
    (-3.238, 0.387, (1.5439, 55.95)),
    (-1.228, 0.169, None),
    (-1.118, 0.319, (1.6713, 19.24)),
    (-5.849, 0.134, None),
    (66.181, 0.657, (1.6713, 19.24)),  # 10
    (-1.961, 0.719, None),
    (5.608, 0.197, (1.6397, 23.53)),
    (1.267, 0.136, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.1935, -1.0726e-01, 6.2172e-02, -3.4691e-01, 1.7231e-01, 2.7118e-01, 2.0594e-01, -6.1247e-01, 0.0, 0.0),
    3: (0.0, -2.5083e-01, 9.4399e-02, -9.7762e-02, 3.3369e-01, -7.6586e-03, -2.954e-04, -8.0204e-04, 0.0, 0.0),
    4: (0.0, -2.1848e-01, 2.001e-02, -4.7454e-03, 9.8414e-02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.8183e-01, -6.4923e-02, -1.0962e+00, 2.0781e+00, -1.0437e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -2.0714e-01, 9.6021e-02, -6.4775e-01, 1.2223e+00, 1.5435e-01, -8.7055e-01, 0.0, 0.0, 0.0),
    7: (-0.79797, 1.3477e-01, -2.4245e-01, 1.171e+00, -2.1788e+00, 1.6307e+00, -5.587e-01, 0.0, 0.0, 0.0),
    8: (0.2853, 4.4388e-01, -1.5318e+00, 5.4823e+00, -1.028e+01, 9.0459e+00, -2.9104e+00, 0.0, 0.0, 0.0),
    9: (0.0, 3.0288e-01, -2.1625e+00, 5.0696e+00, -6.4606e+00, 4.5138e+00, -1.5402e+00, 1.9024e-01, 0.0, 0.0),
    10: (0.0, 2.6739e-01, -1.1545e+00, 2.5863e-01, 5.1331e+00, -1.4441e+01, 2.0676e+01, -1.7177e+01, 7.8181e+00, -1.5105e+00),
    11: (0.53884, 2.1117e-01, -1.7857e-01, -3.6742e-01, 1.0803e+00, -1.3308e+00, 9.9564e-01, -4.5566e-01, 1.1555e-01, -1.2333e-02),
    12: (0.0, -4.0661e-01, 9.0177e-02, 1.2368e-01, -3.3276e-01, 3.8625e-01, -2.3327e-01, 7.6141e-02, -1.2702e-02, 8.441e-04),
    13: (-3.5726, -4.0698e-01, 3.5002e-01, -2.5246e-01, 1.3516e-01, -4.9403e-02, 1.1829e-02, -1.7697e-03, 1.4881e-04, -5.2597e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262534B2/embodiment-3")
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
