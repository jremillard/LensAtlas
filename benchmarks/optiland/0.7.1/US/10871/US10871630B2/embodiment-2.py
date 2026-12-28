"""US10871630B2/embodiment-2: miniature camera lens, 6 elements, 4.339 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.339 / 2
HALF_FIELD = 38.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.243, None),  # 1: stop
    (1.986, 0.338, (1.5957, 38)),
    (4.226, 0.058, None),
    (4.289, 0.633, (1.5314, 55.9)),
    (20.19, 0.038, None),  # 5
    (5.09, 0.235, (1.6448, 23.5)),
    (2.448, 0.221, None),
    (6.982, 0.517, (1.5042, 55.8)),
    (-10.362, 0.486, None),
    (-3.89, 0.408, (2.0995, 21.4)),  # 10
    (-8.763, 0.143, None),
    (1.65, 1.142, (1.547, 55.7)),
    (1.419781, 0.44, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.434, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.024281, -1.6126034e-02, -5.729444e-03, -1.7291768e-02, 1.3629076e-02, -8.901931e-03, 5.136218e-03, -1.84e-03),
    3: (8.3193, -1.8755434e-02, -4.9541655e-02, 3.2845918e-02, 3.838163e-03, -1.2608622e-02, 4.720242e-03, -1.306139e-03),
    4: (4.1682, 2.3274837e-02, -2.9985994e-02, 1.1995116e-02, 4.1864856e-02, -2.7677756e-02, -1.397665e-03, 1.77375e-03),
    5: (-388.14, -2.8494684e-02, 1.4502692e-02, -1.3685338e-01, 7.0109691e-02, 1.564057e-02, -1.305399e-02, 8.62e-04),
    6: (0.19945, -1.2817551e-01, -2.696794e-03, -3.9896256e-02, -3.4402239e-02, 8.6417812e-02, -3.1367949e-02, 1.913335e-03),
    7: (-10.412, -1.5775921e-02, 4.2259009e-02, -1.2900001e-01, 1.9600877e-01, -1.2990113e-01, 3.2573046e-02, 9.39609e-04),
    8: (-98.208, 1.1624776e-02, -1.0850127e-02, 6.8773614e-02, -5.7396141e-02, -3.509835e-03, 2.4468309e-02, -8.95e-03),
    9: (-677.48, -4.567156e-03, -8.1556225e-02, 1.2604503e-01, -9.6262427e-02, 4.2646416e-02, -6.640056e-03, -3.37e-04),
    10: (-22.977, 1.3156402e-01, -2.8844211e-01, 3.9605316e-01, -4.3754137e-01, 3.0516369e-01, -1.16e-01, 1.7607352e-02),
    11: (-13.785, -9.3125101e-02, 2.1017922e-01, -2.6326232e-01, 1.7435179e-01, -6.5172857e-02, 1.2673731e-02, -9.97e-04),
    12: (-17.654, -9.3125101e-02, 3.158491e-02, -3.369585e-03, -1.88119e-05, 3.89567e-05, 2.64004e-06, -6.08e-07),
    13: (-4.7482, -1.3616473e-01, 1.5535441e-02, -2.699091e-03, 1.83e-04, 3.22e-06, -5.32e-07, -1.6e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871630B2/embodiment-2")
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
