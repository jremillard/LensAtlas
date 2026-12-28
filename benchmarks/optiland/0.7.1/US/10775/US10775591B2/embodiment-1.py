"""US10775591B2/embodiment-1: miniature camera lens, 6 elements, 4.317 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.317 / 2
HALF_FIELD = 39.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.253, None),  # 1: stop
    (1.979, 0.398, (1.603, 38)),
    (4.142, 0.049, None),
    (4.269, 0.572, (1.544, 55.9)),
    (14.174, 0.039, None),  # 5
    (5.04, 0.212, (1.639, 23.5)),
    (2.505, 0.258, None),
    (8.832, 0.598, (1.7126, 55.8)),
    (-21.132, 0.469, None),
    (-3.648, 0.428, (1.7, 21.4)),  # 10
    (-10.127, 0.083, None),
    (1.796, 1.106, (1.535, 55.7)),
    (1.504, 0.443, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.437, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10908, -1.3273931e-02, -4.123481e-03, -1.6154393e-02, 1.2874901e-02, -9.590517e-03, 5.341805e-03, -1.56495e-03),
    3: (8.3057, -1.9887574e-02, -4.7914929e-02, 3.3152906e-02, 3.979826e-03, -1.2844918e-02, 4.386869e-03, -1.624811e-03),
    4: (3.1173, 1.7636272e-02, -2.864024e-02, 1.0855995e-02, 4.2259331e-02, -2.6004117e-02, -1.181017e-03, 1.552463e-03),
    5: (-334.05, -2.6978303e-02, 1.6256204e-02, -1.3289862e-01, 7.1619944e-02, 1.5906124e-02, -1.2895965e-02, 1.413547e-03),
    6: (-1.0837, -1.2942552e-01, 4.397699e-03, -3.9526002e-02, -3.3832608e-02, 8.7171571e-02, -3.1610737e-02, 2.170912e-03),
    7: (-10.324, -1.6312967e-02, 4.3631093e-02, -1.2377733e-01, 1.9239081e-01, -1.3076901e-01, 3.2511192e-02, 1.555862e-03),
    8: (-60.269, 2.412672e-03, -2.0225455e-02, 6.6197566e-02, -5.7139411e-02, -2.271239e-03, 2.5841844e-02, -1.0046787e-02),
    9: (-193.34, 1.240779e-03, -7.1161213e-02, 1.2410994e-01, -9.966686e-02, 4.1094905e-02, -6.645035e-03, 6.8205e-05),
    10: (-30.106, 1.3586523e-01, -2.8557839e-01, 3.9439862e-01, -4.381572e-01, 3.0509599e-01, -1.1604537e-01, 1.786082e-02),
    11: (-51.845, -9.0462736e-02, 2.1059454e-01, -2.631281e-01, 1.7438731e-01, -6.5184192e-02, 1.27e-02, -9.94e-04),
    12: (-17.235, -9.0462736e-02, 3.0968983e-02, -3.235635e-03, 2.07724e-05, 4.21e-05, 1.99e-06, -9.56e-07),
    13: (-5.2253, -1.3742441e-01, 1.5455856e-02, -2.671038e-03, 1.89104e-04, 3.14e-06, -6.63e-07, -1.05e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10775591B2/embodiment-1")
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
