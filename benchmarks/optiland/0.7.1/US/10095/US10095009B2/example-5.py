"""US10095009B2/example-5: camera lens, 15 elements, 51.53 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.53 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (74.5663, 4.323, (1.48749, 70.23)),  # 1
    (4455.0323, 0.1, None),
    (80.9477, 1.71, (1.62004, 36.26)),
    (36.5894, 6.226, (1.48749, 70.23)),
    (446.771, 10.613, None),  # 5
    (-232.47, 1.1, (1.804, 46.58)),
    (50.8041, 1.263, None),
    (-55.5719, 0.85, (1.83481, 42.73)),
    (39.0797, 2.1, (1.92286, 18.9)),
    (360.0866, 17.0, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (120.8001, 0.2, (1.52409, 53.79)),
    (55.7603, 3.354, (1.6727, 32.1)),
    (242.6444, 7.5, None),
    (61.4302, 4.5, (1.497, 81.54)),  # 15
    (-20.8247, 0.3, None),
    (70.5666, 0.9, (1.61293, 37)),
    (19.8124, 5.99, None),
    (24.9885, 4.51, (1.7432, 49.34)),
    (-25.0, 0.85, (1.8, 29.84)),  # 20
    (506.8185, 13.933, None),
    (121.2112, 2.454, (1.92286, 20.88)),
    (-39.7245, 1.0, (1.834, 37.16)),
    (20.4799, 7.429, None),
    (-120.5002, 4.0, (1.48749, 70.23)),  # 25
    (-35.2921, 21.551, None),
    (INF, 0.6, (1.54763, 54.98)),
    (INF, 0.81, None),
    (INF, 1.55, (1.54763, 54.98)),
    (INF, 0.5, None),  # 30
    (INF, 0.7, (1.49784, 54.98)),
    (INF, 1.125, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (0.0, -1.5977199e-05, -2.5758548e-05, -3.499771e-06, 4.0656428e-07, -1.9671467e-08, -2.1979498e-09, 2.8442374e-11, 5.5932197e-12, 2.5280785e-12, -2.4797637e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10095009B2/example-5")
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
