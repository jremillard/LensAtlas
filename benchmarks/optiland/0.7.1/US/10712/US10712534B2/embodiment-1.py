"""US10712534B2/embodiment-1: miniature camera lens, 6 elements, 4.106 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.106 / 2.2
HALF_FIELD = 43.755

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (2.072, 0.432, (1.5352, 56.09)),
    (23.499, 0.054, None),
    (5.534, 0.217, (1.6713, 19.24)),
    (3.444, 0.315, None),  # 5
    (-4.475, 0.22, (1.6713, 19.24)),
    (-8.444, 0.181, None),
    (13.196, 0.426, (1.7292, 54.68)),
    (-33.343, 0.737, None),
    (10.968, 0.626, (1.5352, 56.09)),  # 10
    (-2.11, 0.881, None),
    (-1.947, 0.219, (1.713, 53.94)),
    (7.324, 0.137, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.090255, -2.2887e-03, 3.2237e-04, -2.054e-02, 7.4833e-03, 9.1015e-04, -1.832e-03, -1.2638e-03),
    3: (2.3421, 4.5258e-03, -3.3532e-02, 1.8732e-02, -2.5572e-03, -1.1934e-03, -5.7012e-04, 2.0712e-03),
    4: (-10.341, -1.1531e-02, -1.5228e-02, 1.3544e-02, 1.5539e-02, 1.4976e-03, -1.486e-03, -1.7563e-03),
    5: (1.5186, -5.0231e-02, -1.5239e-02, -6.652e-03, 2.2499e-03, 5.8759e-03, 1.9551e-03, -1.7813e-03),
    6: (12.66, -2.1028e-02, 2.8943e-02, -2.1268e-02, -4.1098e-04, 2.2599e-03, 1.4029e-03, 4.1277e-03),
    7: (38.968, -2.1927e-02, 6.9724e-02, 1.3177e-02, -1.1901e-02, 1.1446e-03, -4.6297e-03, 2.9537e-03),
    8: (-12.455, -1.0143e-01, 4.2453e-02, -1.3102e-03, -3.509e-04, 5.6182e-04, -3.9876e-04, 1.3314e-04),
    9: (32.828, -8.6966e-02, 9.7423e-03, -2.5282e-03, 2.6259e-03, -9.2783e-04, 4.7694e-05, 2.3367e-04),
    10: (-7.6643, -2.1945e-02, 6.0395e-03, -3.4257e-03, 3.0193e-04, 6.3824e-06, 3.8318e-06, 5.0075e-08),
    11: (-0.47342, 3.9475e-02, 3.0679e-03, -1.8151e-03, 2.4804e-04, -2.9188e-06, -9.5852e-07, -1.0337e-07),
    12: (-4.4392, -3.3439e-02, 6.2792e-03, 1.1858e-04, -6.6406e-05, -5.9587e-06, 1.2692e-06, -4.6231e-08),
    13: (4.4063, -3.3861e-02, 3.9675e-03, -2.8386e-04, 6.4768e-06, -4.1095e-06, 7.5031e-07, -3.9567e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10712534B2/embodiment-1")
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
