"""US9739987B2/example-3: camera lens, 30 elements, 19.9 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33
EPD = 19.9 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (203.3033, 3.6, (1.755, 52.32)),  # 1
    (70.9391, 27.1004, None),
    (-338.7454, 3.3001, (1.7725, 49.6)),
    (378.5456, 10.5278, None),
    (-265.503, 3.53, (1.43875, 94.66)),  # 5
    (122.8648, 13.601, (1.91082, 35.25)),
    (-19851.3347, 3.6816, None),
    (281.3047, 12.9599, (1.43875, 94.94)),
    (-214.8359, 14.8527, None),
    (238.5428, 15.5435, (1.497, 81.54)),  # 10
    (-142.9598, 0.5234, None),
    (-137.9389, 3.35, (1.83481, 42.72)),
    (106.136, 17.0654, (1.497, 81.54)),
    (-316.9974, 0.4827, None),
    (543.838, 11.0182, (1.53775, 74.7)),  # 15
    (-177.9557, 2.8866, None),
    (133.2953, 17.4933, (1.497, 81.54)),
    (-208.4111, 1.4998, None),
    (349.0362, 3.0377, (1.497, 81.54)),
    (-585.2849, 1.4969, None),  # 20
    (231.8394, 2.3423, (1.53775, 74.7)),
    (27.2866, 10.6024, None),
    (-43.2897, 1.2, (2.001, 29.13)),
    (203.7558, 2.8071, None),
    (-102.0549, 6.6695, (1.69895, 30.13)),  # 25
    (-29.2108, 1.729, (1.6956, 59.05)),
    (-80.593, 0.3005, None),
    (161.3029, 5.2395, (1.83481, 42.72)),
    (-80.8454, 64.0006, None),
    (-52.3914, 1.31, (1.497, 81.54)),  # 30
    (3010.3139, 1.9234, (1.84666, 23.83)),
    (-274.0259, 52.8723, None),
    (INF, 2.0283, None),  # 33: stop
    (119.4012, 3.5996, (1.91082, 35.25)),
    (-414.6305, 1.6311, None),  # 35
    (-106.0887, 3.0, (1.76182, 26.52)),
    (-192.8743, 11.6874, None),
    (62.8957, 5.0727, (1.65844, 50.88)),
    (INF, 0.3004, None),
    (42.0886, 10.3576, (1.43875, 94.94)),  # 40
    (-78.0793, 1.4003, (1.95375, 32.32)),
    (55.8551, 6.2257, None),
    (-253.7994, 6.521, (1.80518, 25.43)),
    (-36.2933, 1.41, (1.804, 46.58)),
    (-105.8885, 0.2, None),  # 45
    (64.2148, 8.2858, (1.48749, 70.24)),
    (-64.2148, 0.2, None),
    (55.2351, 2.2417, (1.91082, 35.25)),
    (20.938, 14.8846, (1.497, 81.54)),
    (-43.1405, 1.6, (1.90043, 37.37)),  # 50
    (58.6237, 0.2008, None),
    (46.2659, 5.8212, (1.84666, 23.83)),
    (184.1153, 3.0, None),
    (INF, 1.4, (1.51633, 64.14)),
    (INF, 1.0, None),  # 55
    (INF, 3.69, (1.51633, 64.14)),
    (INF, 51.2846, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 1.506453e-07, -1.5641141e-07, 1.6501598e-09, -3.9701428e-11, 6.9263338e-13, 1.055663e-17, -7.0509369e-17, 5.3287613e-19, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, 0.0, 1.504542e-06, 0.0, -4.1679388e-10, 0.0, -8.9800509e-12, 0.0, 7.0993908e-14, 0.0, -3.2299521e-16, 0.0, 8.7823289e-19, 0.0, -1.4036759e-21, 0.0, 1.2097861e-24, 0.0, -4.3023907e-28),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739987B2/example-3")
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
