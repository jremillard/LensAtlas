"""US10031319B2/embodiment-4: miniature camera lens, 6 elements, 3.894 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.894 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.43957089, 7.551, (1.661, 20.4)),  # 1
    (7.272587395, 2.689, None),
    (15.77329662, 1.204, (1.565, 58)),
    (3.652720789, 4.945, None),
    (250.2993495, 15.319, (1.661, 20.4)),  # 5
    (30.10406714, 0.443, None),
    (INF, -0.392, None),  # 7: stop
    (11.10344619, 4.121, (1.565, 58)),
    (-12.30274886, 1.489, None),
    (6.804270353, 4.696, (1.565, 58)),  # 10
    (-19.11884977, 0.533, None),
    (-19.53609373, 5.418, (1.661, 20.4)),
    (-18.18195851, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.68, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3742203, -1.134993e-05, 2.143383e-07, -2.208273e-09, 2.834721e-11),
    2: (-0.3317222, -2.972451e-04, 2.667301e-06, 5.987771e-08, 9.966839e-10),
    3: (1.098683, 2.881603e-05, 7.230043e-08, -3.68197e-08, 1.018979e-10),
    4: (-1.247371, 2.408402e-03, 1.54862e-05, -6.379421e-07, 1.207509e-09),
    5: (24.79424, -1.081163e-04, 1.702964e-06, 1.054936e-07, -4.275267e-09),
    6: (16.68624, -1.771239e-04, 2.140118e-05, -3.068005e-07, -7.184557e-09),
    8: (-12.10325, 8.60732e-04, -7.321599e-06, 2.655294e-07, -1.85116e-10),
    9: (-6.073039, -3.880301e-04, 1.104175e-05, -2.678925e-07, 1.854784e-08),
    10: (-0.2364919, -6.788786e-05, 1.138287e-06, 2.125748e-08, 6.449161e-09),
    11: (6.688469, 2.161091e-04, -2.819064e-05, 1.839307e-06, -2.39024e-08),
    12: (12.78124, -5.862967e-04, 5.421206e-06, 3.945899e-07, 1.223898e-08),
    13: (17.69843, 2.908874e-03, -2.877374e-05, 7.152595e-06, -1.897115e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031319B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
