"""US9405107B2/example-2: telephoto lens, 23 elements, 86.53 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27
EPD = 86.53 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (117.4272, 3.2, (1.8061, 40.92)),  # 1
    (80.0239, 15.0, (1.497, 81.54)),
    (-823.3627, 16.93, None),
    (108.8743, 3.2, (1.80518, 25.42)),
    (78.412, 12.0, (1.497, 81.54)),  # 5
    (2771.2664, 0.5, None),
    (130.2209, 6.41, (1.497, 81.54)),
    (705.3472, 7.0, None),
    (-141.3861, 2.5, (1.51633, 64.14)),
    (83.3869, 4.79, None),  # 10
    (-234.2289, 4.11, (1.80518, 25.43)),
    (-84.8614, 2.5, (1.8061, 40.92)),
    (-142.2027, 2.38, None),
    (790.3325, 2.0, (1.6968, 55.53)),
    (25.7309, 5.69, (1.80518, 25.43)),  # 15
    (73.8679, 2.71, None),
    (-93.5415, 1.7, (1.804, 46.58)),
    (775.3039, 1.7, (1.80518, 25.42)),
    (113.6549, 56.61, None),
    (193.006, 4.46, (1.71299, 53.87)),  # 20
    (-117.3332, 0.2, None),
    (53.3973, 5.49, (1.618, 63.33)),
    (419.9389, 0.2, None),
    (35.819, 9.0, (1.497, 81.54)),
    (-365.2507, 1.7, (1.8, 29.84)),  # 25
    (41.7871, 6.15, None),
    (INF, 10.62, None),  # 27: stop
    (161.035, 3.16, (1.8061, 40.92)),
    (-1832.3813, 1.5, (1.80518, 25.42)),
    (37.5034, 11.68, None),  # 30
    (63.0027, 8.05, (1.84666, 23.88)),
    (-39.0282, 0.83, None),
    (-36.8004, 1.5, (1.804, 46.58)),
    (815.535, 10.59, None),
    (40.2061, 6.34, (1.497, 81.54)),  # 35
    (-1859.0564, 1.7, (1.80518, 25.42)),
    (33.4339, 6.31, None),
    (35.6016, 6.63, (1.51633, 64.14)),
    (-1155.031, 28.41, None),
    (INF, 2.3, (1.51633, 64.14)),  # 40
    (INF, 5.02, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    9: (-51.0, -1.9075808e-06, 1.318655e-08, 1.4137719e-09, 2.6952829e-11, -1.6964901e-12, -4.6556068e-14, -3.157132e-16, 1.5831165e-16, -3.0952463e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9405107B2/example-2")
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
