"""US9671594B2/example-8: camera lens, 10 elements, 37.451 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 37.451 / 2.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.48425, 2.55, (1.883, 40.76)),  # 1
    (312.4615, 0.1, None),
    (28.44767, 3.765, (1.755, 52.32)),
    (INF, 0.925, (1.89286, 20.36)),
    (72.9009, 3.472, None),  # 5
    (-179.64329, 1.01, (1.89286, 20.36)),
    (-34.12124, 0.8, (1.80518, 34.44)),
    (20.74707, 8.21, None),
    (INF, 3.897, None),  # 9: stop
    (67.2576, 3.018, (1.61881, 63.85)),  # 10
    (-23.69999, 0.225, None),
    (-19.6845, 4.385, (1.7725, 49.6)),
    (-10.33059, 0.86, (1.60342, 38.03)),
    (21.58841, 7.318, (1.7725, 49.6)),
    (-21.58841, 5.512, None),  # 15
    (-14.87038, 1.25, (1.51633, 64.06)),
    (-63.11483, 8.794, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 4.347, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.04748686, -1.2643757e-18, 1.0861366e-04, -8.4520205e-05, -4.0382583e-05, 5.4862691e-05, -1.8548288e-05, 7.1904074e-07, 1.0273036e-06, -2.3209762e-07, 2.3263051e-10, 6.826898e-09, -9.6610597e-10, -1.0773819e-11, 1.8361776e-11, -1.8742444e-12, -3.827612e-14, 1.8367683e-14, -9.0674763e-16),
    11: (-0.54007933, -1.6447749e-18, 1.3642742e-04, -1.8315531e-05, -1.4752156e-04, 1.3194725e-04, -4.3615088e-05, 2.5432606e-06, 1.9712946e-06, -3.940534e-07, -2.7268032e-08, 1.330231e-08, -2.2666293e-10, -2.281067e-10, 1.2408057e-11, 2.0954418e-12, -1.6023227e-13, -8.2114748e-15, 7.4848916e-16),
    16: (-2.6703883, -1.9493628e-18, -2.5988647e-04, 2.7055432e-04, -1.1145064e-04, 1.3088787e-05, 2.9935587e-06, -8.8653431e-07, 7.4595429e-09, 1.8805937e-08, -1.4435296e-09, -1.6166339e-10, 2.3633113e-11, 8.1183899e-14, -1.4708306e-13, 6.7434703e-15, 1.9896247e-16, -2.8463452e-17, 8.5380305e-19),
    17: (9.635854, -3.1677145e-18, -5.3853036e-06, 6.7743739e-05, -2.2873322e-05, 2.2238254e-08, 9.7674643e-07, -3.6780663e-08, -3.5471226e-08, 3.4859011e-09, 5.0526092e-10, -7.5632122e-11, -2.8646862e-12, 7.473561e-13, -5.0485949e-16, -3.7482821e-15, 8.0824288e-17, 7.8332297e-18, -2.782506e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671594B2/example-8")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
