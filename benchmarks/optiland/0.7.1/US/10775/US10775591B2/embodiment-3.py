"""US10775591B2/embodiment-3: miniature camera lens, 6 elements, 4.338 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.338 / 2.1
HALF_FIELD = 38.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.224, None),  # 1: stop
    (2.174, 0.266, (1.628, 38)),
    (3.213, 0.05, None),
    (3.806, 0.643, (1.4739, 55.9)),
    (15.102, 0.103, None),  # 5
    (9.85, 0.248, (1.5762, 23.5)),
    (5.701, 0.401, None),
    (10.36, 0.326, (2.0978, 55.8)),
    (-13.941, 0.492, None),
    (-2.261, 0.326, (2.0994, 21.4)),  # 10
    (-2.834, 0.887, None),
    (2.49, 0.719, (1.6797, 55.7)),
    (1.314718, 0.492, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.188, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.1288, -8.506335e-03, -6.51483e-03, -9.200365e-03, 6.145246e-03, -8.140678e-03, 4.232052e-03, -2.693159e-03),
    3: (6.2427, -4.70061e-04, -3.3230587e-02, 3.8357493e-02, 1.1538845e-02, -9.606951e-03, 1.26792e-04, -1.1326399e-02),
    4: (4.2841, 1.2082198e-02, -2.3753751e-02, 2.4294915e-02, 4.6153404e-02, -2.5495455e-02, -4.232856e-03, -1.583495e-03),
    5: (-28.227, -7.5143844e-02, 1.3004527e-02, -1.2600217e-01, 7.4409901e-02, 2.4191536e-02, -8.85307e-03, -2.592673e-03),
    6: (18.157, -1.2950266e-01, 5.504332e-03, -3.5507517e-02, -2.3923586e-02, 8.7500567e-02, -3.1920635e-02, 6.97478e-04),
    7: (-78.699, -3.2517676e-02, 3.9772605e-02, -1.5066102e-01, 1.8601392e-01, -1.1899347e-01, 3.5676443e-02, -2.475299e-03),
    8: (61.585, 2.8391293e-02, -3.7189236e-02, 6.8255863e-02, -5.9447381e-02, -5.168457e-03, 2.5107034e-02, -9.997536e-03),
    9: (-822.98, 5.749497e-02, -6.0697109e-02, 1.1964689e-01, -1.0575996e-01, 3.794662e-02, -6.979788e-03, 8.26189e-04),
    10: (-1.633, 2.0072453e-01, -2.8077264e-01, 3.8689094e-01, -4.354756e-01, 3.0696947e-01, -1.1612085e-01, 1.73527e-02),
    11: (-38.004, -7.5572845e-02, 2.0925141e-01, -2.6043941e-01, 1.7379708e-01, -6.5514086e-02, 1.27e-02, -9.67e-04),
    12: (-0.85725, -7.5572845e-02, 2.9161077e-02, -3.476363e-03, -1.73989e-05, 3.36e-05, 8.79e-07, -3.19e-07),
    13: (-3.2931, -1.287904e-01, 1.6441515e-02, -2.740893e-03, 1.76619e-04, 2.93e-06, -5.76e-07, 4.91e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10775591B2/embodiment-3")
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
