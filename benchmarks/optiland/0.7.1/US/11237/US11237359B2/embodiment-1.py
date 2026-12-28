"""US11237359B2/embodiment-1: wide-angle lens, 6 elements, 3.226 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.226 / 2
HALF_FIELD = 45.045

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.104, 0.22, (1.5445, 55.99)),
    (2.319, 0.035, None),
    (2.398, 0.412, (1.5445, 55.99)),
    (15.856, 0.18, None),  # 5
    (2.875, 0.23, (1.6613, 20.37)),
    (2.892, 0.327, None),
    (-4.4, 0.425, (1.5352, 56.09)),
    (-1.959, 0.196, None),
    (-0.76, 0.299, (1.6713, 19.24)),  # 10
    (-1.214, 0.039, None),
    (1.035, 0.891, (1.5352, 56.09)),
    (1.114, 0.936, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1568, -7.2875e-02, 3.3603e-02, -1.6145e-01, 5.3358e-02, 1.0326e-01, 3.1309e-04, -1.226e-01),
    3: (1.4021, -1.226e-02, 1.6171e-02, -3.0419e-01, -1.0593e-01, 3.2723e-01, 2.8781e-01, -5.1854e-01),
    4: (0.65264, 4.8688e-02, 1.6222e-02, -2.2801e-01, -1.4626e-01, 1.2331e-01, 2.5781e-01, -3.4538e-01),
    5: (0.0, -1.3339e-01, 6.7504e-02, -2.0334e-01, 2.7381e-02, 1.0152e-01, -1.1106e-01, 6.3801e-02),
    6: (-5.8262, -1.1424e-01, -4.5043e-02, -1.0909e-01, 1.3167e-02, 1.4635e-01, 1.7379e-01, -1.6371e-01),
    7: (3.0177, -4.8775e-02, -9.5965e-02, 1.9267e-04, 6.4891e-02, 6.4911e-03, -1.1414e-02, -1.0574e-03),
    8: (0.0, -1.3067e-01, 3.5096e-02, 2.2029e-02, -1.7622e-02, 3.1547e-03, 8.6847e-02, -8.0491e-02),
    9: (1.4202, -1.3105e-01, 5.137e-02, 2.428e-02, 8.5318e-03, 1.0189e-02, 5.403e-03, -9.5601e-04),
    10: (-5.6563, -2.2534e-02, -3.3569e-03, 5.3855e-03, -3.354e-04, -3.9483e-03, -1.6615e-03, 1.3642e-04),
    11: (-5.0405, 3.9753e-02, -1.786e-02, -9.5846e-04, 4.6136e-04, 2.401e-04, 6.7627e-05, -3.7355e-05),
    12: (-6.999, -7.428e-02, 1.1116e-02, 1.1978e-04, -4.7149e-05, -5.171e-06, -2.0478e-06, 3.2915e-07),
    13: (-4.4423, -3.9056e-02, 6.7591e-03, -9.4928e-04, 5.3438e-05, -4.9519e-07, -7.5866e-08, 6.675e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237359B2/embodiment-1")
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
