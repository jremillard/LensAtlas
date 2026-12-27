"""US9778446B2/example-3: wide-angle lens, 9 elements, 3.67 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.67 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (21.4367, 0.7, (1.754999, 52.32)),  # 1
    (7.0269, 2.8, None),
    (48.7918, 0.3, (1.882023, 37.22)),
    (6.882, 1.5, None),
    (10.0, 1.7, (1.95906, 17.47)),  # 5
    (21.4174, 15.803, None),
    (INF, 0.4, None),  # 7: stop
    (6.0951, 2.2, (1.7433, 49.33)),
    (35.7143, 0.1, None),
    (17.701, 1.81, (1.592824, 68.63)),  # 10
    (-22.3709, 0.4, (1.72825, 28.46)),
    (6.2265, 0.6, None),
    (5.5555, 1.7, (1.497103, 81.56)),
    (-136.0065, 0.25, None),
    (450.0996, 1.0, (1.820798, 42.71)),  # 15
    (13.8798, 2.622, None),
    (37.1149, 1.993, (1.693501, 53.21)),
    (-11.7781, 4.864, None),
    (INF, 0.8, (1.516798, 64.2)),
    (INF, 0.501331, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 3.5066958e-04, 1.9359941e-04, 4.9050107e-05, -2.5325866e-05, 2.7931493e-06, -7.0110841e-08, 7.1526164e-09, -1.0803832e-08, 2.8175603e-09, -2.1586886e-10),
    4: (0.0, 3.4858892e-04, -1.3011271e-04, 1.5084801e-04, -8.8857996e-05, 1.5260193e-05, 9.6842105e-07, -6.1879153e-07, -6.356632e-08, 3.7592144e-08, -3.262588e-09),
    8: (0.0, 0.0, -8.5929041e-05, 0.0, -4.5645412e-06, 0.0, 1.1593868e-06, 0.0, -1.7453734e-07, 0.0, 1.1000262e-08),
    13: (0.0, 0.0, -5.370597e-04, 0.0, 6.2961265e-06, 0.0, -1.1723697e-05, 0.0, 1.1464639e-06, 0.0, -1.6790893e-07),
    14: (0.0, 0.0, 1.6539674e-03, 0.0, 4.8875406e-05, 0.0, -6.8491919e-06, 0.0, 7.9375254e-07, 0.0, -1.6508704e-07),
    15: (0.0, 0.0, 3.3863863e-04, 0.0, -2.85961e-05, 0.0, 2.3977615e-06, 0.0, 4.0344562e-08, 0.0, -1.7574828e-08),
    16: (0.0, 0.0, 8.4888994e-04, 0.0, -3.9881402e-05, 0.0, 3.960845e-06, 0.0, -8.3558175e-08, 0.0, -1.1836637e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9778446B2/example-3")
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
