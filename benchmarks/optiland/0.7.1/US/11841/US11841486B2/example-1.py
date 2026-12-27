"""US11841486B2/example-1: camera lens, 13 elements, 51.529 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 51.529 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-202.46222, 2.4, (1.6175, 36.25)),  # 1
    (84.17703, 10.655, None),
    (116.82988, 10.0, (1.4586, 90.19)),
    (-99.70316, 1.01, None),
    (58.97589, 6.168, (2.00272, 19.32)),  # 5
    (157.48112, 0.2, None),
    (39.80574, 10.25, (1.59282, 68.62)),
    (93.85195, 0.2, None),
    (32.50135, 7.91, (1.53945, 63.48)),
    (113.27635, 1.5, (1.85896, 22.73)),  # 10
    (30.0896, 2.35, None),
    (48.57213, 1.5, (1.98613, 16.48)),
    (23.70172, 7.0, None),
    (INF, 11.0, None),  # 14: stop
    (-16.62654, 1.8, (1.68948, 31.02)),  # 15
    (-20.47694, 0.2, None),
    (46.52462, 7.524, (1.95375, 32.32)),
    (-24.94567, 1.11, (1.78555, 25.72)),
    (32.9245, 1.205, None),
    (53.58123, 8.896, (1.95375, 32.32)),  # 20
    (-21.67977, 1.21, (1.63849, 34.39)),
    (121.65386, 1.004, None),
    (350.0, 2.0, (1.90602, 23.33)),
    (-350.0, 12.401, None),
    (INF, 2.85, (1.5168, 64.2)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, 1.4134736e-05, 2.6259559e-05, -3.3907589e-06, -2.4053109e-07, 1.0812258e-07, -2.4866912e-09, -1.7843185e-09, 1.2258615e-10, 1.6697433e-11, -1.831739e-12, -7.6120774e-14, 1.4012767e-14, 2.5265457e-17, -5.5017957e-17, 1.1014057e-18, 8.7746514e-20, -2.9531051e-21),
    16: (0.0, 1.5709981e-05, 2.5965284e-05, -4.247536e-06, -1.2459177e-08, 1.0406812e-07, -8.5930892e-09, -1.0929846e-09, 1.6907154e-10, 4.3662373e-12, -1.5987613e-12, 1.5986683e-14, 8.3615812e-15, -2.3879418e-16, -2.3215598e-17, 9.2450531e-19, 2.6760815e-20, -1.2643529e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-1")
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
