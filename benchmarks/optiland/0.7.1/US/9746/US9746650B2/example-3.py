"""US9746650B2/example-3: camera lens, 18 elements, 16.55 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 16.55 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (119.99678, 1.79, (1.92286, 18.9)),  # 1
    (63.9373, 5.522, (1.755, 52.32)),
    (195.05992, 0.1, None),
    (59.0786, 5.463, (1.883, 40.76)),
    (192.79122, 0.725, None),  # 5
    (627.02735, 2.0, (1.85135, 40.1)),
    (14.59519, 8.676, None),
    (-34.35895, 1.01, (1.83481, 42.72)),
    (34.35895, 3.0, (2.00069, 25.46)),
    (125.80011, 0.1, None),  # 10
    (49.82939, 5.309, (1.8, 29.84)),
    (-31.71549, 0.74, None),
    (-23.97541, 1.0, (1.72916, 54.68)),
    (-55.46402, 24.065, None),
    (31.23616, 3.86, (1.68893, 31.16)),  # 15
    (-86.11797, 3.019, None),
    (INF, 3.35, None),  # 17: stop
    (70.00056, 0.85, (1.92286, 18.9)),
    (21.26715, 5.639, (1.497, 81.54)),
    (-31.67454, 1.5, None),  # 20
    (-36.77591, 3.587, (1.801, 34.97)),
    (-16.15989, 0.8, (1.6134, 44.27)),
    (36.11698, 5.478, None),
    (22.66252, 5.181, (1.61881, 63.85)),
    (-31.77612, 2.0, None),  # 25
    (-838.3217, 2.459, (1.5168, 64.2)),
    (-39.01268, 1.267, None),
    (-39.83267, 0.82, (1.8061, 40.93)),
    (18.51849, 3.597, (1.48749, 70.24)),
    (59.99935, 2.922, None),  # 30
    (180.44878, 3.0, (1.92286, 18.9)),
    (-180.44878, 14.264, None),
    (INF, 2.15, (1.54763, 54.98)),
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 0.511, None),  # 35
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (0.0, 5.677951e-05, -9.9107714e-06, 6.3151724e-07, -1.4471388e-09, -8.7684282e-10, -2.7965362e-11, 8.3874377e-13, 1.0734344e-13, 3.5568984e-15, -8.0078506e-17, -1.438303e-17, -5.1422247e-19, 3.6116557e-20),
    7: (0.0, -2.5443972e-05, 2.7910134e-05, -7.2391669e-06, 6.120601e-07, 6.459279e-09, -2.421179e-09, -8.1351334e-11, 5.9294218e-12, 9.1792699e-13, -1.2832639e-14, -4.0610296e-15, 3.8790012e-17, 5.4875418e-18),
    15: (0.0, -1.6505926e-05, 7.1247472e-07, 4.0120941e-08, -3.324134e-08, 2.2077363e-09, 1.8842384e-10, -1.4744024e-11, -1.0398613e-12, 7.5863243e-14, 0.0, 0.0, 0.0, 0.0),
    24: (0.0, -2.8019103e-05, 4.9221596e-06, -5.6627353e-07, -1.5893688e-08, 3.1562998e-09, 3.8501889e-10, 1.1014506e-11, -2.5862728e-12, -4.1562149e-13, -3.1260025e-14, 2.3816854e-15, 8.0657653e-16, -4.6505118e-17),
    25: (0.0, 1.3320477e-05, 1.762666e-06, -2.1724548e-07, -1.2582268e-08, 1.5072585e-09, 2.4146909e-10, 2.7296944e-12, -1.2224101e-12, -1.650622e-13, -4.4411006e-15, 9.6920388e-16, -3.4090174e-17, 9.7373429e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9746650B2/example-3")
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
