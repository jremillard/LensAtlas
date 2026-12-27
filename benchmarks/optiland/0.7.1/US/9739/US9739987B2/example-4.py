"""US9739987B2/example-4: camera lens, 30 elements, 19.85 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33
EPD = 19.85 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (206.2478, 3.6, (1.83481, 42.72)),  # 1
    (73.6755, 28.363, None),
    (-414.1587, 3.3001, (1.804, 46.58)),
    (378.1742, 10.0697, None),
    (-203.7117, 3.5307, (1.497, 81.54)),  # 5
    (126.783, 14.8567, (1.9165, 31.6)),
    (-800.529, 1.4943, None),
    (333.3336, 13.3218, (1.43875, 94.94)),
    (-183.4719, 14.0204, None),
    (199.5391, 17.3922, (1.497, 81.54)),  # 10
    (-131.2369, 0.3242, None),
    (-128.6939, 3.3505, (1.8515, 40.78)),
    (115.091, 15.6314, (1.497, 81.54)),
    (-355.9889, 6.5632, None),
    (459.3712, 12.9818, (1.53775, 74.7)),  # 15
    (-156.5869, 0.2014, None),
    (137.0094, 15.6708, (1.497, 81.54)),
    (-277.4188, 1.4999, None),
    (360.3858, 3.0389, (1.497, 81.54)),
    (-557.9596, 1.603, None),  # 20
    (216.32, 2.4009, (1.53775, 74.7)),
    (27.2953, 10.4367, None),
    (-42.9945, 1.2, (2.001, 29.13)),
    (192.128, 2.4232, None),
    (-105.2604, 6.7166, (1.69895, 30.13)),  # 25
    (-28.831, 2.6322, (1.6956, 59.05)),
    (-82.9675, 0.3, None),
    (162.6223, 5.2344, (1.83481, 42.72)),
    (-80.5636, 62.7958, None),
    (-51.8139, 1.31, (1.497, 81.54)),  # 30
    (1155.869, 1.9895, (1.84666, 23.83)),
    (-303.9788, 52.3243, None),
    (INF, 2.5109, None),  # 33: stop
    (118.6003, 3.8001, (1.91082, 35.25)),
    (-340.2735, 2.5, None),  # 35
    (-105.2797, 3.0, (1.76182, 26.52)),
    (-211.7385, 10.7447, None),
    (59.6286, 5.2859, (1.65844, 50.88)),
    (INF, 0.7143, None),
    (42.1381, 10.1467, (1.43875, 94.94)),  # 40
    (-79.4704, 1.4, (1.95375, 32.32)),
    (57.3111, 4.8082, None),
    (-211.6643, 5.9778, (1.80518, 25.43)),
    (-36.7566, 1.41, (1.804, 46.58)),
    (-107.9111, 0.2974, None),  # 45
    (65.4459, 7.6951, (1.48749, 70.24)),
    (-65.4459, 0.9133, None),
    (52.8061, 1.6002, (1.91082, 35.25)),
    (20.4963, 12.8564, (1.497, 81.54)),
    (-42.9103, 1.6003, (1.90043, 37.37)),  # 50
    (57.8695, 1.1479, None),
    (49.795, 3.2238, (1.84666, 23.83)),
    (250.6338, 3.0, None),
    (INF, 1.4, (1.51633, 64.14)),
    (INF, 1.0, None),  # 55
    (INF, 3.69, (1.51633, 64.14)),
    (INF, 54.3476, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 1.506453e-07, -1.5641141e-07, 1.6501598e-09, -3.9701428e-11, 6.9263338e-13, 1.055663e-17, -7.0509369e-17, 5.3287613e-19, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    21: (0.0, 0.0, 1.504542e-06, 0.0, -4.1679388e-10, 0.0, -8.9800509e-12, 0.0, 7.0993908e-14, 0.0, -3.2299521e-16, 0.0, 8.7823289e-19, 0.0, -1.4036759e-21, 0.0, 1.2097861e-24, 0.0, -4.3023907e-28),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739987B2/example-4")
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
