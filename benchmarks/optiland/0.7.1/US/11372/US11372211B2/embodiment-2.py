"""US11372211B2/embodiment-2: miniature camera lens, 6 elements, 4.121 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.121 / 2
HALF_FIELD = 34.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.401, None),  # 1: stop
    (21.763, 0.274, (1.5462, 55.95)),
    (179.776, 0.07, None),
    (1.249, 0.304, (1.6682, 20.4)),
    (0.938, 0.233, None),  # 5
    (2.95, 0.579, (1.5462, 55.95)),
    (2.746, 0.022, None),
    (2.034, 0.29, (1.6682, 20.4)),
    (2.544, 0.194, None),
    (6.91, 0.511, (1.5462, 55.95)),  # 10
    (-1.935, 2.117, None),
    (11.365, 0.37, (1.5142, 56.26)),
    (1.722, 0.35, None),
    (INF, 0.21, (1.5183, 64.17)),
    (INF, 0.202, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (149.44, 3.0605e-01, -1.0456e-01, -1.1149e-01, 2.9921e-01, -2.7498e-01, 1.2369e-01, -1.8898e-02),
    3: (-915750.0, 3.6299e-01, 3.2291e-02, -2.3799e-01, 4.0673e-01, -2.9703e-01, -7.477e-03, 1.2677e-01),
    4: (-4.602, -1.7883e-01, 4.4583e-01, -3.9332e-01, 4.4609e-02, 1.6998e-01, -9.7363e-02, 1.1616e-02),
    5: (-4.4679, -2.0079e-01, 3.6941e-01, -6.9094e-01, 1.5928e+00, -2.5054e+00, 2.103e+00, -6.8332e-01),
    6: (7.0602, -1.3809e-01, -2.4106e-02, 1.8751e-01, -8.2338e-01, 1.5931e+00, -1.4222e+00, 4.588e-01),
    7: (-386.38, -4.3931e-01, 3.5552e-02, 1.358e+00, -2.7579e+00, 2.4406e+00, -1.0565e+00, 1.8931e-01),
    8: (-103.13, -6.4468e-01, 4.0875e-01, 1.0394e-01, 4.1432e-01, -1.6651e+00, 1.6459e+00, -5.1745e-01),
    9: (-28.028, -2.9909e-01, -4.1648e-02, 6.6235e-01, -1.0334e+00, 8.7804e-01, -4.1572e-01, 8.7766e-02),
    10: (-99.849, -5.7111e-02, -7.6629e-04, -9.9685e-02, 3.229e-01, -2.989e-01, 1.2141e-01, -1.862e-02),
    11: (-2.1663, -2.0374e-02, 7.8552e-02, -1.4948e-01, 1.6868e-01, -7.9839e-02, 1.7846e-02, -1.5733e-03),
    12: (31.803, -2.9136e-01, 1.2406e-01, -1.0074e-02, -1.5805e-02, 5.8139e-03, -5.8074e-04, -6.2419e-06),
    13: (-7.2997, -1.7032e-01, 1.118e-01, -4.9782e-02, 1.4084e-02, -2.445e-03, 2.3588e-04, -9.5847e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11372211B2/embodiment-2")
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
