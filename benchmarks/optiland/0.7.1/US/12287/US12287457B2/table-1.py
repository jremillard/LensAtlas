"""US12287457B2/table-1: camera lens, 19 elements, 32.028 mm, f/1.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25
EPD = 32.028 / 1.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-375.48753, 2.0, (1.51633, 64.14)),  # 1
    (41.61374, 12.442, None),
    (-50.77397, 1.85, (1.8061, 40.93)),
    (751.41459, 11.33, (1.755, 52.32)),
    (-74.65707, 0.939, None),  # 5
    (247.91657, 6.789, (1.8515, 40.78)),
    (-93.10744, 2.01, (1.69895, 30.13)),
    (-132.38227, 1.0, None),
    (-622.93948, 6.109, (1.71848, 55.58)),
    (-68.47115, 1.6, (1.73622, 28.43)),  # 10
    (106.96983, 0.723, None),
    (139.78186, 6.51, (1.67471, 57.76)),
    (-144.98029, 0.162, None),
    (-677.05462, 2.0, (1.78174, 25.91)),
    (469.19581, 0.15, None),  # 15
    (126.78629, 4.153, (1.62741, 60.1)),
    (394.6849, 0.101, None),
    (47.91818, 7.151, (1.98613, 16.48)),
    (184.56988, 0.25, None),
    (34.67041, 11.884, (1.79337, 48.66)),  # 20
    (-83.57508, 1.01, (1.71207, 29.4)),
    (74.94803, 0.6, None),
    (104.76893, 1.3, (1.95906, 17.47)),
    (22.74495, 7.0, None),
    (INF, 10.006, None),  # 25: stop
    (-16.73226, 1.7, (1.68948, 31.02)),
    (-27.38218, 0.1, None),
    (110.45346, 6.951, (1.883, 39.22)),
    (-20.37452, 1.22, (1.69895, 30.13)),
    (175.14157, 5.684, (1.816, 46.62)),  # 30
    (-30.64835, 1.5, None),
    (-125.00429, 1.3, (1.48749, 70.24)),
    (INF, 11.001, None),
    (INF, 2.15, (1.54763, 54.98)),
    (INF, 1.31, None),  # 35
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 1.125, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    26: (0.0, 1.0918413e-04, -3.9247588e-07, 5.6253829e-09, -1.5368868e-10, 2.6112443e-12, -2.6476673e-14, 1.5967794e-16, -5.2941766e-19, 7.4321084e-22),
    27: (0.0, 1.1221929e-04, -4.5041583e-08, -1.3422782e-08, 4.4663683e-10, -8.3275411e-12, 9.2612242e-14, -6.0654418e-16, 2.1589277e-18, -3.2224891e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12287457B2/table-1")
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
