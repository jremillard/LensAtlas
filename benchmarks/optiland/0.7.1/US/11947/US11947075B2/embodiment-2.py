"""US11947075B2/embodiment-2: miniature camera lens, 9 elements, 6.858 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.858 / 2
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (3.499, 0.738, (1.5444, 55.82)),
    (10.444, 0.077, None),
    (4.871, 0.249, (1.64, 23.54)),
    (2.998, 0.029, None),  # 5
    (3.313, 0.652, (1.5444, 55.82)),
    (6.702, 0.455, None),
    (-32.521, 1.266, (1.5444, 55.82)),
    (-32.895, 0.426, None),
    (10.201, 0.495, (1.5444, 55.82)),  # 10
    (43.481, 0.438, None),
    (-6.143, 0.237, (1.64, 23.54)),
    (-13.644, 0.033, None),
    (4.164, 0.436, (1.5444, 55.82)),
    (5.125, 0.25, None),  # 15
    (7.734, 1.493, (1.5444, 55.82)),
    (9.242, 0.34, None),
    (2.494, 0.514, (1.5346, 55.69)),
    (1.759, 0.7, None),
    (INF, 0.11, (1.5168, 64.17)),  # 20
    (INF, 0.161, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.085368, 1.0867e-03, -9.3703e-04, 4.053e-04, -1.6381e-04, 6.5852e-06, -1.9027e-07, 1.5686e-07, -7.3387e-08, -2.3035e-08),
    3: (-34.472, -1.9525e-02, 8.7309e-03, -2.9444e-03, 5.5804e-04, -6.1027e-05, -1.7806e-06, 5.11e-07, 3.2364e-07, -9.6476e-08),
    4: (-16.355, -2.89e-02, 1.2502e-02, -2.8547e-03, 5.1984e-04, -5.4073e-05, 6.2606e-06, 1.6416e-09, 3.0037e-07, -1.3952e-07),
    5: (-13.077, 3.8128e-03, -1.3402e-03, 2.2709e-03, -9.312e-04, 1.8424e-04, 1.6176e-05, -2.8625e-06, -7.3983e-07, -6.5328e-08),
    6: (-16.073, 2.2979e-02, -4.9153e-03, 9.0544e-04, -9.7642e-05, -9.6767e-06, 9.6054e-06, 1.7294e-06, 3.0329e-07, -2.3334e-07),
    7: (9.6067, -5.4116e-03, 1.4754e-03, -7.0864e-04, 4.5396e-06, -1.4691e-05, -5.1195e-06, 1.4715e-06, 1.6623e-07, -8.531e-08),
    8: (-74.927, -1.0753e-02, -1.079e-03, 4.5505e-04, -1.9696e-04, -1.418e-06, 6.876e-06, -3.719e-07, -3.8648e-07, 5.4717e-09),
    9: (-548.15, -1.4195e-02, 4.2315e-04, -9.8153e-05, 1.8043e-05, 2.3642e-06, -7.5366e-08, -9.7901e-08, 8.748e-09, 2.9026e-09),
    10: (-130.69, -1.3249e-03, -2.3515e-03, 5.9956e-05, 2.3226e-05, -1.1612e-07, -4.0066e-08, -2.1178e-08, 3.5869e-10, 5.6342e-10),
    11: (-5394.5, -1.5493e-02, 3.3862e-03, -8.178e-04, -1.7561e-04, 1.0429e-04, -1.6183e-05, 8.022e-07, 1.5132e-09, 6.2064e-10),
    12: (4.3393, -6.2617e-04, 5.834e-03, -2.7843e-03, 5.5012e-04, -5.5468e-05, 2.4392e-06, -8.3426e-09, -2.6842e-09, -1.4529e-09),
    13: (15.417, -9.1385e-03, 5.4768e-03, -1.9215e-03, 3.1751e-04, -2.6871e-05, 9.0084e-07, -3.7379e-09, 4.7712e-10, 9.9752e-11),
    14: (-6.6764, -1.3203e-02, 1.7491e-03, -5.4205e-04, 6.6339e-05, -6.0708e-06, 2.255e-07, 5.0464e-09, 3.2074e-10, 2.3728e-12),
    15: (-1.6508, -1.015e-02, 8.2962e-04, -1.6108e-04, 1.512e-05, -6.0001e-07, 7.9758e-09, 8.8495e-11, -2.4489e-13, -1.0323e-13),
    16: (-1.6508, -1.2367e-02, 1.1642e-03, -1.5574e-04, 1.4681e-05, -6.2916e-07, 6.8151e-09, 6.6285e-11, 1.7285e-12, 9.4783e-14),
    17: (-1.6508, -6.4843e-03, 9.5673e-04, -1.5976e-04, 1.4818e-05, -6.1904e-07, 7.3258e-09, 8.5674e-11, 5.7277e-13, -4.5573e-14),
    18: (-6.7309, -3.7023e-02, 4.9745e-03, -3.6396e-04, 1.9322e-05, -7.6608e-07, 1.8382e-08, -2.0525e-10, 2.7646e-13, 1.343e-14),
    19: (-4.1134, -2.4201e-02, 4.1261e-03, -4.6488e-04, 3.2984e-05, -1.3965e-06, 3.2499e-08, -3.2856e-10, -2.8408e-13, 1.8439e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11947075B2/embodiment-2")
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
