"""US10168507B2/example-2: camera lens, 9 elements, 48.5 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 48.5 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.462, 4.0, (1.744, 44.8)),  # 1
    (-401.938, 0.4, None),
    (24.675, 3.75, (1.744, 44.8)),
    (36.318, 1.43, None),
    (-2851164.75, 1.05, (1.6398, 34.5)),  # 5
    (16.989, 4.39, None),
    (INF, 2.49, None),  # 7: stop
    (INF, 2.5, (1.4971, 81.6)),
    (-31.467, 1.44, None),
    (-20.256, 0.76, (1.68893, 31.1)),  # 10
    (20.256, 6.3, (1.883, 39.2)),
    (-21.575, 2.5, None),
    (101.467, 0.9, (1.51742, 52.4)),
    (18.492, 10.24, None),
    (-51.599, 1.11, (1.54072, 47.2)),  # 15
    (26.074, 5.8, (1.72916, 54.7)),
    (-36.427, 20.0, None),
    (INF, 2.85, (1.51742, 52.4)),
    (INF, 1.11, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, 4.3707006e-05, -3.2969457e-05, 9.270976e-06, -8.8165438e-07, -5.2095182e-08, 8.3173818e-09, 9.9225471e-10, -2.9447457e-13, -1.2759594e-11, -1.1892807e-12, -4.2710521e-14, 1.4797878e-14, 2.0250791e-15, 8.7049377e-17, -1.4340354e-17, -3.9022476e-18, 2.8086059e-19),
    9: (0.0, 8.9423218e-05, -3.4636238e-05, 1.0640833e-05, -1.3156012e-06, 1.2873148e-09, 1.0885268e-08, 4.4475421e-10, -6.2069306e-11, -1.0918216e-11, -3.1518599e-13, 3.8125232e-14, 1.3297291e-14, 2.4707931e-16, 2.3636168e-17, -1.0778452e-17, -1.1037857e-18, 1.0612794e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168507B2/example-2")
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
