"""US10534159B2/example-1: wide-angle lens, 5 elements, 3.46 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.46 / 2
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.0892, None),  # 1: stop
    (2.5275, 0.7037, (1.544, 55.86)),
    (-7.8271, 0.0306, None),
    (8.6825, 0.22, (1.65, 21.54)),
    (3.9874, 0.3606, None),  # 5
    (5.2535, 0.331, (1.65, 21.54)),
    (4.4075, 0.1666, None),
    (-2.8941, 0.7096, (1.535, 55.66)),
    (-1.1305, 0.02, None),
    (INF, 0.32, (1.65, 21.54)),  # 10
    (INF, 0.0872, None),
    (3.0336, 0.5987, (1.535, 55.66)),
    (1.0235, 0.3101, None),
    (INF, 0.21, (1.535, 55.66)),
    (INF, 0.7565, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.148802, -2.887821e-02, 3.026424e-02, -1.374101e-01, 1.377095e-01, -7.015731e-02, 0.0, 0.0),
    3: (0.0, -2.733741e-01, 7.796026e-01, -1.538486e+00, 1.412076e+00, -5.16088e-01, 0.0, 0.0),
    4: (0.0, -2.889923e-01, 9.249086e-01, -1.554286e+00, 8.326769e-01, 3.955885e-01, -4.87462e-01, 0.0),
    5: (-47.06963, -6.086739e-02, 1.908483e-01, -2.840034e-01, -7.892814e-02, 2.289272e-01, -1.157822e-01, 0.0),
    6: (-12.74885, -2.007774e-01, -1.717906e-01, 5.950494e-01, -1.06591e+00, 9.954069e-01, -5.359733e-01, 1.535226e-01),
    7: (0.0, -8.179784e-02, -3.213358e-01, 6.395106e-01, -7.332953e-01, 4.98725e-01, -1.689457e-01, 2.386488e-02),
    8: (2.344877, 1.593138e-01, -2.97116e-01, 3.381519e-01, -1.539021e-01, 3.868724e-02, -1.303166e-02, 3.246073e-03),
    9: (-3.337037, -1.137373e-01, 6.022854e-02, -7.478688e-02, 1.264111e-01, -6.792372e-02, 1.304963e-02, -5.857932e-04),
    10: (0.0, 1.142899e-01, -1.856793e-01, 1.028382e-01, -3.061701e-02, 2.041302e-03, 1.247246e-03, -2.256971e-04),
    11: (0.0, 2.03206e-01, -2.708022e-01, 1.547547e-01, -5.15852e-02, 1.038296e-02, -1.169341e-03, 5.64433e-05),
    12: (0.1040152, -1.580853e-01, 1.057566e-02, 1.965436e-02, -7.828849e-03, 1.33344e-03, -1.112773e-04, 3.724387e-06),
    13: (-4.825857, -9.62545e-02, 3.561953e-02, -7.67282e-03, 7.510134e-04, -1.266426e-07, -5.698958e-06, 3.187182e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10534159B2/example-1")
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
