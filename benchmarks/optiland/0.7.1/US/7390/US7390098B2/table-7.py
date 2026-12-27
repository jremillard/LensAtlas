"""US7390098B2/table-7: camera lens, 13 elements, 9.495 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent
EPD = 9.495 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (137.548, 3.8, (1.49015, 57.2)),  # 1
    (32.902, 23.33, None),
    (-141.738, 2.0, (1.58913, 61.3)),
    (28.227, 75.096, None),
    (83.999, 3.3, (1.62004, 36.3)),  # 5
    (-288.161, 1.8, None),
    (-41.991, 1.5, (1.62041, 60.3)),
    (25.645, 5.0, (1.62588, 35.7)),
    (-105.81, 0.3, None),
    (35.985, 3.5, (1.62004, 36.3)),  # 10
    (82.49, 6.386, None),
    (INF, 10.737, None),  # 12: stop
    (149.645, 1.5, (1.80609, 33.3)),
    (39.126, 2.0, None),
    (313.632, 4.0, (1.48749, 70.4)),  # 15
    (-53.406, 0.3, None),
    (44.978, 7.5, (1.497, 81.6)),
    (-26.07, 1.5, (1.80609, 33.3)),
    (57.753, 1.2, None),
    (86.958, 4.3, (1.5168, 64.2)),  # 20
    (-64.325, 0.3, None),
    (57.715, 7.7, (1.497, 81.6)),
    (-46.579, 31.0, None),
    (75.5, 5.0, (1.834, 37.3)),
    (INF, 16.4, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-91.88655, 3.78951e-06, -5.39148e-10, -1.49128e-13, 1.34374e-16),
    2: (-0.60615, -4.49233e-06, 8.10351e-09, -7.8177e-12, 1.64759e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7390098B2/table-7")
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
