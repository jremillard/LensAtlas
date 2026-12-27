"""US11841486B2/example-13: camera lens, 15 elements, 32.024 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 32.024 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-80.28635, 2.0, (1.48749, 70.24)),  # 1
    (42.98733, 13.0, None),
    (-63.79046, 1.86, (1.62004, 36.26)),
    (51.39741, 12.441, (1.88299, 40.78)),
    (-144.73231, 0.1, None),  # 5
    (176.27919, 7.877, (2.00069, 25.46)),
    (-160.05852, 0.1, None),
    (24017.51177, 11.145, (1.497, 81.54)),
    (-53.46758, 2.02, (1.95906, 17.47)),
    (-141.7615, 0.1, None),  # 10
    (73.80784, 6.228, (1.43875, 94.66)),
    (-6705.69476, 0.1, None),
    (135.56611, 4.2, (1.497, 81.54)),
    (188.15073, 5.524, None),
    (48.95259, 5.513, (1.95906, 17.47)),  # 15
    (205.45635, 0.253, None),
    (25.65935, 8.918, (1.59282, 68.62)),
    (-442.23226, 1.2, (1.80809, 22.76)),
    (17.92257, 5.504, None),
    (INF, 5.0, None),  # 20: stop
    (-17.88285, 1.5, (1.68948, 31.02)),
    (-49.72259, 0.5, None),
    (213.0272, 6.649, (1.816, 46.62)),
    (-19.33525, 1.12, (1.62004, 36.26)),
    (47.67656, 6.689, (1.88299, 40.78)),  # 25
    (-31.38846, 14.098, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    21: (0.0, 1.7715606e-04, 1.7074166e-05, -5.3189612e-06, -1.7052372e-07, 1.0629596e-07, 3.7804819e-10, -1.7627478e-09, 3.7456752e-11, 2.1780336e-11, -1.0619291e-12, -1.6070128e-13, 1.2952078e-14, 4.9200989e-16, -7.4222889e-17, 6.6519028e-19, 1.6312319e-19, -5.4198359e-21),
    22: (0.0, 1.7642986e-04, 1.6476812e-05, -4.6629565e-06, -2.6282483e-07, 1.1534278e-07, -2.9531996e-10, -1.9368547e-09, 8.2583641e-11, 1.9811305e-11, -1.3990529e-12, -1.1461723e-13, 1.1207794e-14, 2.9951674e-16, -4.5040584e-17, 5.5182976e-20, 7.2914615e-20, -1.3034388e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-13")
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
