"""US9477081B2/example-5: wide-angle lens, 12 elements, 2.32 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 2.32 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.3684, 0.9, (1.76802, 49.24)),  # 1
    (9.8845, 5.562, None),
    (14.54922, 2.102, (1.85026, 32.27)),
    (4.76284, 3.263, None),
    (-14.40439, 0.919, (1.43875, 94.93)),  # 5
    (7.17813, 1.203, None),
    (370.36612, 0.81, (1.43875, 94.93)),
    (6.21441, 3.8, (1.57501, 41.5)),
    (-16.16775, 0.2, None),
    (11.89219, 5.409, (1.84666, 23.78)),  # 10
    (4.67295, 3.221, (1.6398, 34.46)),
    (-40.07584, 1.0, None),
    (INF, 0.946, None),  # 13: stop
    (16.72395, 2.108, (1.603, 65.44)),
    (-23.88344, 1.025, None),  # 15
    (42.02299, 1.001, (1.883, 40.76)),
    (5.78192, 2.684, (1.43875, 94.93)),
    (-8.62362, 0.2, None),
    (8.28735, 3.366, (1.43875, 94.93)),
    (-6.28601, 0.98, (1.84666, 23.78)),  # 20
    (-8.42547, 1.0, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 4.001, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (0.0, 1.499661e-03, -2.7219255e-04, 1.8434531e-05, -2.8435061e-07, -1.0643544e-09, -7.1264967e-10, 1.5341078e-11, 3.8327523e-12, -6.5462697e-13, -5.2170476e-15, 3.5259154e-15),
    2: (0.0, 1.4055821e-03, -1.99278e-04, 3.8616484e-06, 4.9469469e-07, -1.8386387e-09, 2.7777953e-10, 1.0095603e-10, 5.1860189e-12, 8.5093318e-13, -1.5275724e-14, -1.650598e-14),
    14: (0.0, 2.0982745e-04, 0.0, -7.7241588e-06, 0.0, 3.2533896e-07, 0.0, -2.9576025e-08, 0.0, -1.0590043e-10, 0.0, 0.0),
    15: (0.0, 3.0652946e-04, 0.0, -1.9379868e-05, 0.0, 8.2026333e-07, 0.0, -1.9027027e-08, 0.0, -5.1944177e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9477081B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
