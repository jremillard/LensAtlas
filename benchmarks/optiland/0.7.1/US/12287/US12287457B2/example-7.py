"""US12287457B2/example-7: camera lens, 17 elements, 32.015 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23
EPD = 32.015 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (125.7062, 2.0, (1.481, 58.56)),  # 1
    (31.10811, 16.659, None),
    (-41.62266, 1.85, (1.48381, 58.04)),
    (-180.22621, 0.433, None),
    (577.01458, 4.667, (1.99827, 17.5)),  # 5
    (-128.95645, 2.98, None),
    (-60.32679, 1.6, (1.59799, 38.2)),
    (120.77856, 0.293, None),
    (96.79214, 16.506, (1.59282, 68.62)),
    (-34.5176, 2.0, (1.96322, 27.49)),  # 10
    (-55.32247, 0.1, None),
    (548.34765, 4.0, (2.00069, 25.46)),
    (-260.44696, 0.1, None),
    (114.07574, 8.107, (1.5931, 61.42)),
    (-125.02189, 0.1, None),  # 15
    (45.39753, 5.907, (1.61698, 60.5)),
    (97.76183, 0.36, None),
    (35.30164, 8.671, (1.86596, 41.4)),
    (451.4364, 1.01, (1.75562, 27.22)),
    (36.94392, 1.85, None),  # 20
    (61.14358, 1.3, (1.77421, 26.29)),
    (21.24536, 9.368, None),
    (INF, 10.658, None),  # 23: stop
    (-22.22605, 1.21, (1.87078, 21.46)),
    (-110.31722, 3.5, (1.9439, 26.98)),  # 25
    (-31.87002, 0.1, None),
    (35.62614, 7.192, (1.91949, 36.05)),
    (-42.5613, 1.21, (1.69463, 30.38)),
    (31.56263, 2.0, None),
    (60.21733, 4.592, (1.8061, 40.73)),  # 30
    (-69.19818, 11.01, None),
    (INF, 2.15, (1.54763, 54.98)),
    (INF, 1.31, None),
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 1.114, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    30: (0.0, -3.8832363e-06, -1.3837629e-07, 4.5016314e-09, -8.2103198e-11, 8.5623613e-13, -5.2452031e-15, 1.8371138e-17, -3.2833677e-20, 2.1581715e-23),
    31: (0.0, 5.1039857e-06, -1.2077911e-07, 3.7710259e-09, -6.7507922e-11, 6.8923185e-13, -4.021523e-15, 1.2813265e-17, -1.8796185e-20, 6.7070565e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12287457B2/example-7")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
