"""US11988821B2/example-12: zoom lens, 29 elements, 19.674 to 44.983 mm, f/2.75 to 2.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, d17, d25, d28, d36
    1: (19.674, 2.75, 1.4, 25.465, 4.556, 20.018),
    2: (44.983, 2.76, 46.751, 1.396, 1.889, 1.404),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.4093492e-06, -9.2344811e-09, 9.4724546e-12, -5.0886254e-15, -1.2372005e-20, 1.2674042e-21, 1.5426198e-25, -6.432724e-28, 2.09532e-31),
    3: (0.0, -6.4177718e-06, 7.946253e-10, 3.9132089e-12, -1.1189623e-14, 6.6920423e-18, 7.4433425e-21, -5.3578418e-24, -1.0913053e-26, 9.1947649e-30),
    16: (0.0, -2.2422091e-07, -2.4861004e-12, -2.1241977e-13, 2.4268941e-16, 5.1205982e-20, -2.4175303e-22, 1.1861361e-26, 1.6409289e-28, -6.7350733e-32),
    30: (0.0, -1.5944892e-07, -6.7275573e-10, 4.1919468e-12, -4.352649e-15, -2.4604441e-17, 3.9723046e-20, 2.1106331e-22, -7.4095211e-25, 7.1030921e-28),
}  # fmt: skip


def rows(d17, d25, d28, d36):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (892.49525, 2.399, (1.8061, 33.27)),  # 1
        (34.82975, 13.151, None),
        (56.26982, 1.8, (1.90366, 31.31)),
        (41.90958, 12.0, None),
        (-108.9377, 1.8, (1.81973, 46.03)),  # 5
        (317.92224, 8.72, None),
        (119.33157, 5.196, (1.7888, 28.43)),
        (-544.36982, 2.813, None),
        (-621.74991, 5.803, (1.437, 95.1)),
        (-86.16729, 0.131, None),  # 10
        (183.7306, 1.801, (1.65455, 39.33)),
        (118.18071, 10.319, None),
        (77.1847, 1.801, (1.85243, 23.78)),
        (50.158, 11.233, (1.437, 95.1)),
        (-315.93924, 1.244, None),  # 15
        (168.92201, 8.089, (1.6968, 55.53)),
        (-85.24746, d17, None),
        (123.39767, 1.101, (1.91082, 35.25)),
        (32.73033, 7.716, None),
        (424.39507, 0.961, (1.497, 81.61)),  # 20
        (31.59016, 4.801, (1.85134, 23.31)),
        (204.42787, 2.775, None),
        (-57.58046, 1.001, (1.84999, 26.84)),
        (-600.69551, 1.411, (1.84999, 43)),
        (-213.24817, d25, None),  # 25
        (820.72889, 4.357, (1.58471, 39.53)),
        (-45.41822, 1.051, (1.75341, 52.32)),
        (366.89329, d28, None),
        (INF, 1.5, None),  # 29: stop
        (80.39416, 4.523, (1.801, 34.97)),  # 30
        (-121.0249, 0.121, None),
        (-425.40151, 2.0, (1.72465, 28.77)),
        (-204.94084, 1.16, None),
        (147.52786, 8.01, (1.53775, 74.7)),
        (-36.61292, 1.101, (1.81796, 44.43)),  # 35
        (792.64131, d36, None),
        (62.69211, 5.441, (1.497, 81.61)),
        (-265.89994, 0.12, None),
        (270.3594, 4.852, (1.53001, 49.37)),
        (-73.76871, 0.121, None),  # 40
        (98.1102, 1.101, (1.8485, 43.79)),
        (42.61664, 4.659, (1.84666, 23.83)),
        (201.5063, 0.201, None),
        (50.23818, 8.667, (1.59282, 68.62)),
        (-40.81754, 1.05, (1.9, 23.78)),  # 45
        (30.27224, 3.286, None),
        (115.25643, 8.265, (1.497, 81.61)),
        (-24.34721, 1.05, (1.89, 37.23)),
        (-866.21591, 2.524, None),
        (112.17456, 7.192, (1.51742, 52.43)),  # 50
        (-45.92041, 2.0, None),
        (INF, 3.62, (1.5168, 64.2)),
        (INF, 40.311, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-12")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
