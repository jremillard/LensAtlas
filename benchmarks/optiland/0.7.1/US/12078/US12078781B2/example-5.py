"""US12078781B2/example-5: camera lens, 10 elements, 30.24 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.24 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-76.1348, 1.73, (1.9515, 29.83)),  # 1
    (15.0001, 3.19, None),
    (18.0725, 2.84, (1.92286, 20.88)),
    (-66.041, 3.0, None),
    (INF, 4.2, None),  # 5: stop
    (-13.0001, 1.44, (1.9515, 29.83)),
    (-16.5923, 1.06, None),
    (-38.7778, 1.0, (1.92286, 18.9)),
    (24.2741, 5.39, (1.497, 81.54)),
    (-12.3773, 0.1, None),  # 10
    (321.0749, 4.67, (1.804, 46.53)),
    (-15.0, 1.5, None),
    (105.7274, 2.87, (2.1042, 17.02)),
    (-48.1042, 0.71, (1.91082, 35.25)),
    (15.5506, 11.99, None),  # 15
    (72.8761, 1.1, (1.804, 46.53)),
    (25.7022, 4.05, (1.48749, 70.24)),
    (-183.2984, 21.3, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 0.018224, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.795008e-04, -1.2768788e-05, 2.2581673e-07, -1.4474178e-09, -3.4512091e-11, 7.5137553e-13, -4.0449003e-15),
    2: (0.0, 4.9649727e-04, -1.2408547e-05, 1.4782551e-07, 1.1413604e-09, -4.7074741e-11, -6.2725959e-13, 1.9481145e-14),
    6: (0.0, 2.97010703e-04, -7.3623094e-07, -3.6350826e-08, -1.3747205e-09, 1.7369773e-11, 2.0405753e-13, -3.7613652e-15),
    7: (0.0, 4.5267274e-04, 8.733422e-07, -2.5119411e-08, -1.0133429e-09, 1.0990016e-11, 8.4017708e-14, -1.782763e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-5")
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
