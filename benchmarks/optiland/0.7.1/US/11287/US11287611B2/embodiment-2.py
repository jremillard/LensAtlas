"""US11287611B2/embodiment-2: miniature camera lens, 6 elements, 3.372 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.372 / 2.35
HALF_FIELD = 43.825

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.045, None),  # 1: stop
    (3.385, 0.278, (1.5445, 55.99)),
    (4.357, 0.255, None),
    (-9.4, 0.746, (1.5445, 55.99)),
    (-9.675, 0.066, None),  # 5
    (-46.86, 0.356, (1.6613, 20.37)),
    (42.314, 0.059, None),
    (-17.043, 0.573, (1.5352, 56.09)),
    (-1.813, 0.481, None),
    (-0.948, 0.215, (1.6713, 19.24)),  # 10
    (-1.179, 0.038, None),
    (1.106, 0.721, (1.5352, 56.09)),
    (1.059, 1.77, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (19.192, 1.3699e-01, -1.5112e-01, 1.1562e+00, -2.1184e+00, -7.8299e+00, 3.1042e+01, -2.9778e+01, 0.0, 0.0),
    3: (34.507, 2.7745e-01, -6.4171e-02, -2.3001e-01, 1.4003e+00, -1.5055e+00, -1.3815e+00, -3.3288e+00, 0.0, 0.0),
    4: (140.82, 5.966e-03, -6.9795e-02, -4.3635e-01, -5.5661e-01, 1.2939e+00, 6.0051e+00, -2.0894e+01, 0.0, 0.0),
    5: (98.727, -1.296e-01, -2.0446e-01, -1.4789e-01, 1.5155e-01, -1.63e-01, 9.149e-02, 1.7653e-01, 0.0, 0.0),
    6: (-100.09, -1.3898e-01, -1.8763e-01, -1.2746e-01, 9.5267e-02, -3.4629e-02, -1.4552e-01, 3.789e-01, 0.0, 0.0),
    7: (-72165.0, -7.8022e-02, -8.0818e-02, -2.9443e-02, 1.1976e-02, 3.6215e-03, -3.6955e-02, 3.9985e-02, 0.0, 0.0),
    8: (15.872, -9.1718e-02, 1.5695e-02, -3.8113e-03, -4.493e-02, -2.4153e-02, 8.6942e-02, -1.5562e-02, -3.2096e-03, -4.6069e-03),
    9: (0.99988, -1.2825e-01, 7.0086e-02, 2.0084e-02, -1.5645e-03, 4.1048e-03, 2.5296e-03, -1.0163e-03, -8.7464e-05, 7.4635e-04),
    10: (-4.8587, 1.1171e-02, -7.5137e-03, 1.0268e-02, -1.8391e-04, -4.5096e-03, -1.4165e-03, 1.967e-03, -3.0715e-05, -1.9507e-04),
    11: (-5.5312, 6.85e-02, -9.5044e-03, -5.8327e-04, 4.244e-04, 1.5374e-04, 8.6641e-06, -3.2568e-05, -2.3433e-07, 4.7363e-07),
    12: (-2.8824, -4.8095e-02, 6.5566e-03, 1.437e-04, -1.7548e-05, -4.137e-06, -2.554e-06, 4.4817e-07, 7.7313e-09, -3.2389e-09),
    13: (-2.6431, -4.1803e-02, 8.6546e-03, -9.9831e-04, 5.5899e-05, 3.2346e-07, -1.1364e-08, -2.3588e-08, -3.5834e-11, 7.485e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11287611B2/embodiment-2")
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
