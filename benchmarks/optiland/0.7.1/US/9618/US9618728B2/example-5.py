"""US9618728B2/example-5: camera lens, 13 elements, 51.12 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.12 / 2.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (863.1374, 1.26, (1.84666, 23.78)),  # 1
    (21.1333, 6.04, (1.603, 65.44)),
    (-59.0877, 0.1, None),
    (24.099, 4.0, (1.80139, 45.45)),
    (-202.0278, 1.6, None),  # 5
    (-85.255, 1.1, (1.80139, 45.45)),
    (19.9998, 2.44, None),
    (-61.0941, 0.94, (1.51742, 52.43)),
    (23.9108, 2.3, (1.84666, 23.78)),
    (57.0507, 8.31, None),  # 10
    (198.2152, 3.15, (2.00272, 19.32)),
    (-48.1489, 2.87, None),
    (INF, 16.11, None),  # 13: stop
    (-3208.8965, 2.1, (1.91082, 35.25)),
    (-60.5432, 0.1, None),  # 15
    (105.8085, 3.46, (1.7725, 49.6)),
    (-21.9424, 0.95, (1.84666, 23.78)),
    (34.072, 1.5, None),
    (38.012, 3.07, (1.90366, 31.32)),
    (-81.7497, 1.7, None),  # 20
    (-95.879, 1.0, (1.80809, 22.76)),
    (35.9067, 3.5, None),
    (74.8444, 2.0, (1.883, 40.76)),
    (200.0037, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),  # 25
    (INF, 23.52, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (-0.58680617, -1.2447769e-05, 5.5607953e-06, -8.229833e-07, 5.1383807e-08, 1.3805599e-09, -2.3445326e-10, -7.8513622e-12, 9.1487665e-13, 2.9058233e-14, 2.654135e-14, -2.1048379e-15, -2.7729364e-16, 2.2689421e-17, 7.5771641e-22),
    7: (-0.25239113, -3.0841177e-05, 9.5268314e-06, -2.3115475e-06, -2.1010866e-08, 1.5789565e-08, 1.0621441e-09, -5.0458397e-11, -1.5442955e-11, -1.3002081e-12, 1.8740459e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9618728B2/example-5")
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
