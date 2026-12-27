"""US9575295B2/example-1: camera lens, 13 elements, 6.29 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.29 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (156.2192, 1.11, (1.91082, 35.25)),  # 1
    (35.7119, 7.0608, (1.59282, 68.63)),
    (-165.426, 0.1, None),
    (33.482, 4.6925, (1.72916, 54.68)),
    (141.4516, 0.9202, None),  # 5
    (47.0526, 0.7, (1.85135, 40.1)),
    (7.0608, 5.0157, None),
    (-19.4913, 0.7, (1.881, 40.14)),
    (102.1156, 0.1, None),
    (25.4647, 2.1998, (1.95906, 17.47)),  # 10
    (-93.3475, 19.3091, None),
    (INF, 2.3, None),  # 12: stop
    (13.373, 3.5002, (1.68893, 31.08)),
    (80.5753, 0.1, None),
    (15.5791, 3.3877, (1.497, 81.54)),  # 15
    (-47.9471, 0.5, (1.7552, 27.51)),
    (10.3264, 2.4631, None),
    (11.9036, 3.794, (1.4971, 81.56)),
    (-10.0297, 2.2364, None),
    (12.6049, 2.0524, (1.59282, 68.63)),  # 20
    (INF, 0.603, None),
    (-17.0873, 0.7, (1.8208, 42.71)),
    (9.8542, 3.6868, None),
    (21.0362, 3.083, (1.80139, 45.45)),
    (-32.9609, 2.0, None),  # 25
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 3.0593, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    6: (0.0, -7.1536679e-05, 3.2057065e-06, -1.5915324e-06, 3.0418662e-07, -1.3103328e-08, -7.251979e-10, -3.7200289e-11, 1.5230898e-11, -7.1113191e-13),
    7: (-2.5612011, 6.5636953e-04, 7.8733704e-05, -4.1131982e-05, 5.6926986e-06, 5.6881422e-08, -7.2373507e-08, -2.1833682e-09, 1.6915061e-09, -1.1232172e-10),
    13: (0.0, -7.0470241e-05, 1.1113949e-05, -1.7265597e-06, -1.0021079e-07, 8.1562915e-08, -2.7109847e-09, -2.8577722e-09, 4.7191081e-10, -2.0512169e-11),
    14: (0.0, -1.2992795e-05, 9.1086179e-06, -3.1065189e-07, -1.3680178e-07, 1.8228321e-08, 1.671562e-08, 7.8862551e-10, -1.2511819e-09, 1.319213e-10),
    18: (0.0, -2.4278465e-04, 3.1971382e-06, -8.0122532e-07, 1.155067e-08, -2.3458253e-09, -2.9371788e-10, 1.2446729e-10, 0.0, 0.0),
    19: (0.0, 1.025832e-04, -3.6999141e-06, 1.2083498e-06, -4.4919955e-07, -4.3895741e-09, 1.1900643e-08, -1.1030483e-09, 0.0, 0.0),
    22: (0.0, 2.4470381e-05, 7.8740583e-05, 1.9959312e-05, -5.2335598e-06, -7.0848226e-07, 2.3497712e-07, -1.3912186e-08, 0.0, 0.0),
    23: (0.0, -4.377499e-04, 1.9419403e-04, -2.8219284e-05, 4.2244037e-06, 5.5513183e-07, -4.0987831e-07, 4.621676e-08, 0.0, 0.0),
    24: (0.0, 1.7303708e-04, -5.7340774e-05, 1.5163269e-05, -1.3266879e-06, -3.0736725e-08, 1.4120648e-08, -8.9346079e-10, 0.0, 0.0),
    25: (0.0, 3.73567e-04, -3.8471581e-05, 4.6382788e-06, -5.0180252e-07, 2.2549505e-07, -4.5189851e-08, 2.4401311e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575295B2/example-1")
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
