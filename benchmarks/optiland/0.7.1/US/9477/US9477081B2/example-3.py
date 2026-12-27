"""US9477081B2/example-3: wide-angle lens, 13 elements, 2.4 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 2.4 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-21474.83648, 1.686, (1.58913, 61.25)),  # 1
    (15.06697, 2.486, None),
    (16.86958, 0.802, (1.497, 81.54)),
    (6.1316, 3.269, None),
    (-31.54843, 0.802, (1.497, 81.54)),  # 5
    (5.20574, 1.66, None),
    (-52.64058, 1.751, (1.92286, 18.9)),
    (214.02928, 3.005, (1.738, 32.26)),
    (-9.47401, 0.307, None),
    (-6.2295, 2.65, (1.7725, 49.6)),  # 10
    (-10.60708, 0.916, None),
    (19.02998, 3.416, (1.804, 46.58)),
    (4.52918, 3.374, (1.60562, 43.7)),
    (-26.55282, 1.002, None),
    (INF, 1.001, None),  # 15: stop
    (9.16758, 2.7, (1.497, 81.54)),
    (-11.22203, 0.171, None),
    (31.63062, 0.802, (1.883, 40.76)),
    (5.45241, 3.023, (1.43875, 94.93)),
    (-13.3998, 0.171, None),  # 20
    (8.20567, 3.625, (1.43875, 94.93)),
    (-6.57412, 0.805, (1.883, 40.76)),
    (-11.73505, 1.0, None),
    (INF, 0.8, (1.51633, 64.14)),
    (INF, 3.992, None),  # 25
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    1: (-45.18842, 2.2215434e-03, -4.6111256e-04, 4.3292428e-05, -1.8490079e-06, -2.7486071e-08, 3.4638401e-09, 3.1042712e-10, 5.4178934e-11, -1.129121e-11, 3.4480997e-13, 8.3000478e-15),
    2: (-0.39049273, 2.4170077e-03, -3.6420709e-04, 5.4029768e-06, 5.460444e-07, 4.4332667e-08, -5.373424e-10, 5.1415518e-10, 1.935728e-11, -1.3459792e-11, 4.6917769e-13, 2.6923755e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9477081B2/example-3")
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
