"""US10379320B2/embodiment-3: miniature camera lens, 6 elements, 3.894 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.894 / 1.8
HALF_FIELD = 42.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.187, 0.785, (1.544, 56.1)),
    (5.019, 0.076, None),
    (7.109, 0.469, (2.099763, 34.63)),
    (11.787, 0.065, None),  # 5
    (-14.398, 0.229, (1.615, 25.3)),
    (-2.74, 0.089, None),
    (-1.873, 0.238, (2.145693, 20.48)),
    (-3.989, 0.177, None),
    (4.755, 0.815, (1.544, 56.2)),  # 10
    (-2.092, 0.745, None),
    (-3.206, 0.633, (1.526, 53.1)),
    (2.613534, 0.428, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.2930182, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0768, -2.4656867e-02, -4.404011e-03, 2.77744e-04, -2.1293586e-02, 2.831539e-02, -1.7834953e-02, 2.650198e-03),
    3: (12.568, -1.9620671e-01, 6.3430725e-02, -3.0150638e-02, 1.1674731e-02, -4.58666e-04, -2.679094e-03, -1.763337e-03),
    4: (19.335, -1.7697894e-01, 2.9483128e-02, 1.4275015e-02, -2.3020081e-02, 1.0907287e-02, -9.938197e-03, 3.32474e-03),
    5: (-1212.5, -7.9490071e-02, -1.6582388e-01, 1.6123655e-01, -5.3549616e-02, 3.615599e-03, -3.70611e-04, 5.72788e-04),
    6: (-26.817, -4.0509726e-02, -1.8045863e-01, 1.3263959e-01, 1.902717e-03, -1.0223045e-02, -3.166603e-03, 1.390317e-03),
    7: (-5.7204, -5.886658e-03, -7.6509565e-02, 8.2072042e-02, -1.8033057e-02, 2.95648e-03, -1.922482e-03, 3.66031e-04),
    8: (-0.24191, -9.619914e-03, 5.5541446e-02, 2.8696834e-02, -1.3545835e-02, -5.406218e-03, 2.388419e-03, 3.50908e-05),
    9: (-10.8, -6.1247308e-02, 9.7380309e-02, -1.6989563e-02, -1.470847e-03, 9.37559e-04, -9.06529e-05, -4.31e-06),
    10: (5.7488, -4.6604588e-02, 2.2033671e-02, -1.9362352e-02, 6.813071e-03, -1.034528e-03, -3.74e-05, 3.72e-05),
    11: (-0.020969, 1.0668875e-01, -3.3979968e-02, 2.379597e-03, 7.45338e-04, -2.53836e-04, 1.85358e-05, 2.63e-05),
    12: (0.13926, 1.0668875e-01, -5.1906214e-02, 2.3689795e-02, -7.43884e-03, 9.57087e-04, 1.56589e-04, -3.39e-05),
    13: (-1.0734, 2.1473749e-02, 6.968629e-03, -3.88026e-04, -4.98e-05, 1.09e-05, -7.83e-07, 2.03e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10379320B2/embodiment-3")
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
