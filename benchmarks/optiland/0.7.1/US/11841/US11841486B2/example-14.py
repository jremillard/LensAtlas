"""US11841486B2/example-14: camera lens, 14 elements, 29.079 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 29.079 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-741.84965, 4.557, (2.00001, 16.35)),  # 1
    (-133.27267, 2.137, None),
    (-88.69549, 2.0, (1.51957, 51.33)),
    (30.12135, 17.951, None),
    (-43.59777, 1.86, (1.7222, 28.89)),  # 5
    (50.07951, 14.509, (1.99166, 26.42)),
    (-73.94447, 0.2, None),
    (102.81602, 12.918, (1.72183, 55.41)),
    (-47.50103, 2.02, (1.96573, 16.71)),
    (-188.35959, 0.1, None),  # 10
    (282.52887, 4.513, (1.43875, 94.66)),
    (-146.67361, 0.01, None),
    (51.37757, 3.531, (1.59522, 67.73)),
    (63.46607, 6.5, None),
    (49.8244, 5.0, (2.00001, 15)),  # 15
    (197.53926, 0.25, None),
    (27.63615, 9.109, (1.59522, 67.73)),
    (-134.79322, 1.55, (1.8537, 22.31)),
    (18.23355, 5.5, None),
    (INF, 5.487, None),  # 20: stop
    (-18.30655, 1.5, (1.63029, 39.17)),
    (-48.92302, 5.529, (1.48984, 65.39)),
    (-24.64229, 0.1, None),
    (56.8924, 6.0, (1.79341, 48.66)),
    (-36.65031, 16.342, None),  # 25
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    24: (0.0, -1.6809135e-06, -2.1517689e-07, 9.2942401e-09, -2.1073323e-10, 2.8305897e-12, -2.3236997e-14, 1.1475262e-16, -3.1366558e-19, 3.6536989e-22),
    25: (0.0, 8.5774318e-06, -2.0857403e-07, 6.7208947e-09, -1.2334691e-10, 1.3706654e-12, -9.4138699e-15, 3.9270429e-17, -9.1668061e-20, 9.2574233e-23),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-14")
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
