"""US10914921B2/embodiment-1: miniature camera lens, 6 elements, 4.058 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.058 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (2.004, 0.433, (1.5449, 55.93)),
    (6.718, 0.038, None),
    (3.235, 0.219, (1.6713, 19.24)),
    (2.847, 0.321, None),  # 5
    (-4.297, 0.21, (1.6713, 19.24)),
    (-14.403, 0.105, None),
    (6.244, 0.467, (1.5352, 56.09)),
    (-17.796, 0.734, None),
    (11.582, 0.762, (1.5352, 56.09)),  # 10
    (-1.665, 0.619, None),
    (-2.062, 0.393, (1.7292, 54.68)),
    (4.712, 0.189, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.28609, 4.6104e-03, 5.5869e-03, -1.4217e-02, 1.6978e-02, 1.1059e-03, -9.6911e-03, 7.0332e-03),
    3: (-141.94, -1.7888e-02, 4.0836e-03, 1.7177e-02, 1.1417e-02, -8.0423e-04, -9.0186e-03, 9.2545e-03),
    4: (-19.306, -4.113e-02, -1.1471e-02, 2.196e-02, 1.922e-02, 1.0885e-03, -8.9476e-03, -2.3533e-03),
    5: (-0.97074, -5.4912e-02, -3.2599e-02, 2.2004e-03, 1.0734e-02, -7.0046e-03, -7.2597e-03, 6.8249e-03),
    6: (13.505, 2.6954e-03, -5.6378e-03, -1.1664e-02, -3.7001e-03, -5.4947e-03, 4.1442e-03, 1.6594e-02),
    7: (111.7, -4.0821e-02, 5.5191e-02, 1.4253e-02, -1.6183e-02, 6.1114e-03, -3.5089e-03, 2.447e-03),
    8: (-36.569, -1.0827e-01, 4.5358e-02, 2.695e-03, -1.07e-03, -2.6481e-04, -5.0506e-04, -2.0572e-04),
    9: (114.54, -7.1829e-02, 2.1997e-03, -4.9744e-03, 4.6401e-03, 7.3097e-06, -2.0833e-04, 1.7619e-04),
    10: (-137.38, -3.8672e-02, 1.2369e-02, -3.1925e-03, -5.7664e-05, 4.9085e-05, 2.6245e-05, -4.0954e-06),
    11: (-0.63547, 2.9793e-02, 5.7212e-03, -6.0131e-04, 2.4205e-04, -3.5926e-05, -6.2509e-06, 1.1026e-06),
    12: (-3.7831, -2.4609e-02, 5.5022e-03, 1.5972e-04, -6.322e-05, -6.0897e-06, 1.5376e-06, -7.5146e-08),
    13: (0.82632, -3.8121e-02, 4.0403e-03, -2.5769e-04, 1.94e-05, -6.3984e-06, 8.1632e-07, -3.2953e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10914921B2/embodiment-1")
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
