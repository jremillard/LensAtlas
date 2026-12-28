"""US11960061B2/embodiment-2: miniature camera lens, 6 elements, 9.509 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 9.509 / 2.45
HALF_FIELD = 20.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.658, None),  # 1: stop
    (2.973, 1.177, (1.5444, 55.82)),
    (-15.189, 0.812, None),
    (-6.288, 0.372, (1.661, 20.53)),
    (12.891, 0.7, None),  # 5
    (4.529, 0.23, (1.5444, 55.82)),
    (4.235, 1.909, None),
    (-7.553, 0.301, (1.67, 19.39)),
    (-4.859, 0.03, None),
    (-82.392, 1.01, (1.67, 19.39)),  # 10
    (-36.252, 0.605, None),
    (-5.704, 1.318, (1.5346, 55.69)),
    (29.813, 0.4, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.343, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.24293, 3.6724e-04, -2.5928e-05, -8.9795e-05, 1.3988e-04, -1.2701e-04, 6.2264e-05, -1.7517e-05, 2.6482e-06, -1.6973e-07),
    3: (-83.064, 5.1483e-04, 1.663e-04, 1.6696e-04, -3.293e-04, 2.3055e-04, -9.1352e-05, 2.0976e-05, -2.5991e-06, 1.3079e-07),
    4: (-77.557, -1.8599e-02, 3.9055e-02, -3.5669e-02, 2.5778e-02, -1.3845e-02, 5.1751e-03, -1.256e-03, 1.7668e-04, -1.088e-05),
    5: (13.929, 7.3577e-03, 1.2746e-02, -3.4533e-03, -1.5564e-03, 3.4508e-03, -2.444e-03, 9.3988e-04, -1.9465e-04, 1.708e-05),
    6: (4.3372, -4.6314e-02, 2.0506e-02, -4.8873e-03, 5.2074e-03, -5.1167e-03, 2.7645e-03, -8.5328e-04, 1.4241e-04, -1.0001e-05),
    7: (3.6676, -3.1835e-02, 1.4424e-02, -3.7835e-03, 4.7439e-03, -4.6968e-03, 2.4837e-03, -7.3528e-04, 1.1489e-04, -7.2224e-06),
    8: (9.871, -2.9956e-03, -1.0989e-03, -3.7239e-03, -2.3433e-03, 3.0589e-03, -1.3103e-03, 2.7569e-04, -2.8502e-05, 1.2143e-06),
    9: (1.3207, 2.878e-02, -2.8224e-02, 1.1853e-02, -6.2923e-03, 3.0494e-03, -9.898e-04, 1.8879e-04, -1.8915e-05, 7.7939e-07),
    10: (-99.0, 2.231e-02, -2.9258e-02, 1.7037e-02, -5.5498e-03, 1.1028e-03, -1.3457e-04, 9.4266e-06, -3.0889e-07, 1.7953e-09),
    11: (0.30632, -8.0818e-03, -5.0088e-03, 3.3092e-03, -7.4247e-04, 4.9148e-05, 8.6864e-06, -2.007e-06, 1.5566e-07, -4.4667e-09),
    12: (-1.1087, -3.4429e-03, -7.8293e-03, 4.4898e-03, -9.5267e-04, 6.0379e-05, 9.8005e-06, -2.1124e-06, 1.509e-07, -3.9508e-09),
    13: (-74.621, -5.3371e-03, -3.7593e-03, 1.9676e-03, -4.9997e-04, 7.7854e-05, -7.9938e-06, 5.3286e-07, -2.0843e-08, 3.6071e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11960061B2/embodiment-2")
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
