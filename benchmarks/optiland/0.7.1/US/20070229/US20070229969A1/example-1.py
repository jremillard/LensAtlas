"""US20070229969A1/example-1: zoom lens, 18 elements, 16.4 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 16.4 / 3.61

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    7: (0.0, 2.383e-05, -5.0335e-08, 1.7795e-10, -6.5132e-13, 1.6069e-15),
    25: (0.0, 5.4171e-05, 1.3027e-07, -1.4452e-10, 6.9268e-12, 2.553e-14),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (800.109, 2.0, (1.84666, 23.78)),  # 1
    (71.245, 0.01, (1.514, 42.83)),
    (71.245, 6.748, (1.835, 42.98)),
    (-1157.957, 0.15, None),
    (54.727, 4.937, (1.835, 42.98)),  # 5
    (126.408, 1.834, None),
    (110.474, 1.25, (1.76743, 49.48)),
    (12.655, 7.351, None),
    (-28.246, 2.19, (1.80518, 25.46)),
    (-18.235, 0.01, (1.514, 42.83)),  # 10
    (-18.235, 1.0, (1.883, 40.8)),
    (118.256, 0.915, None),
    (48.829, 3.562, (1.76182, 26.61)),
    (-27.195, 1.773, None),
    (-18.148, 1.2, (1.883, 40.8)),  # 15
    (-34.493, 16.744, None),
    (INF, 0.852, None),  # 17: stop
    (29.796, 1.0, (1.835, 42.98)),
    (17.086, 0.01, (1.514, 42.83)),
    (17.086, 4.024, (1.56883, 56.04)),  # 20
    (-1654.917, 10.106, None),
    (16.419, 6.949, (1.5168, 64.2)),
    (-52.956, 0.98, None),
    (-591.972, 1.685, (1.76743, 49.48)),
    (45.56, 2.536, None),  # 25
    (-772.135, 1.4, (1.90366, 31.32)),
    (21.847, 0.01, (1.514, 42.83)),
    (21.847, 6.748, (1.5168, 64.2)),
    (-21.845, 37.2581, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20070229969A1/example-1")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
