"""US9170406B2/example-8: wide-angle lens, 26 elements, 10.35 mm, f/2.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29
EPD = 10.35 / 2.66

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1079.7109, 5.016, (1.776, 50.4)),  # 1
    (40.6379, 16.812, None),
    (70.6003, 3.0, (1.776, 50.4)),
    (34.6336, 20.248, None),
    (-75.2088, 1.921, (1.87269, 40.73)),  # 5
    (69.9608, 5.663, (1.84661, 23.78)),
    (155.0273, 4.015, None),
    (167.2084, 15.409, (1.77008, 50.99)),
    (-72.4251, 1.91, None),
    (293.3134, 15.392, (1.55309, 45.05)),  # 10
    (-59.3134, 1.725, (1.86182, 32.2)),
    (-161.2014, 0.787, None),
    (139.4703, 1.423, (1.883, 40.76)),
    (57.6342, 13.923, (1.54039, 71.46)),
    (-733.1409, 7.12, None),  # 15
    (-787.2462, 11.194, (1.43875, 94.93)),
    (-62.2642, 0.454, None),
    (184.9554, 6.661, (1.43875, 94.93)),
    (-220.7365, 2.02, None),
    (52.5066, 1.408, (1.44282, 88.8)),  # 20
    (26.3343, 8.632, None),
    (-138.3142, 1.2, (1.69697, 56.26)),
    (48.3182, 9.55, None),
    (90.7181, 3.196, (1.86309, 39.54)),
    (-380.457, 29.44, None),  # 25
    (-41.9144, 1.305, (1.63793, 53.62)),
    (70.7686, 3.658, (1.85819, 40.29)),
    (-124.5144, 26.58, None),
    (INF, 0.265, None),  # 29: stop
    (169.8921, 2.692, (1.46555, 85)),  # 30
    (-120.1611, 0.227, None),
    (86.4249, 2.093, (1.7598, 27.78)),
    (324.1785, 14.055, None),
    (125.7251, 6.365, (1.56779, 65.21)),
    (-27.3304, 1.232, (1.75106, 52.89)),  # 35
    (-278.3151, 13.633, None),
    (70.0963, 5.428, (1.56892, 61.56)),
    (-41.333, 0.187, None),
    (42.1502, 7.343, (1.66098, 58.45)),
    (-24.6401, 1.2, (1.86012, 38.23)),  # 40
    (22.3294, 1.655, None),
    (42.1646, 7.805, (1.46314, 71.96)),
    (-16.1936, 1.2, (1.86237, 40.89)),
    (1897.9531, 2.318, None),
    (164.8672, 8.441, (1.49839, 80.25)),  # 45
    (-21.6206, 0.0, None),
    (INF, 3.7, (1.51633, 64.14)),
    (INF, 29.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.3035485e-06, -2.1387402e-09, 9.636382e-13, -2.4855294e-16, 3.071088e-20),
    3: (0.0, -3.8293724e-06, -1.4243176e-09, 2.8103137e-12, -1.4856811e-15, 2.9821812e-19),
    20: (0.0, 2.1741748e-06, 1.7935823e-09, -4.0611399e-12, 1.057617e-14, -7.8733976e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9170406B2/example-8")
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
