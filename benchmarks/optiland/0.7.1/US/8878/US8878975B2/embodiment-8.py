"""US8878975B2/embodiment-8: miniature camera lens, 4 elements, 1.79 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.79 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.092, None),  # 1: stop
    (0.77086, 0.375, (1.544, 55.9)),
    (2.63691, 0.121, None),
    (-57.1429, 0.229, (1.634, 23.8)),
    (2.91941, 0.095, None),  # 5
    (-3.3714, 0.408, (1.544, 55.9)),
    (-0.43419, 0.03, None),
    (-5.177, 0.308, (1.544, 55.9)),
    (0.51797, 0.3, None),
    (INF, 0.15, (1.517, 64.2)),  # 10
    (INF, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.590207, 1.29944e-01, -9.0202e-01, 8.45259e+00, -4.07801e+01, 0.0, 0.0, 0.0),
    3: (0.950844, -8.97079e-01, -2.40064e+00, -1.16892e+01, 2.71627e+01, 0.0, 0.0, 0.0),
    4: (1.0, -1.94216e+00, -1.89219e+00, -4.45207e+01, 3.90039e+02, -7.03478e+02, 0.0, 0.0),
    5: (-43.7226, -3.6254e-01, -1.30995e+00, -5.04117e+00, 5.54399e+01, 0.0, 0.0, 0.0),
    6: (0.0, 7.95369e-01, -1.12124e+00, 2.73425e+01, -3.44447e+02, 1.68048e+03, -3.91685e+03, 3.60094e+03),
    7: (-3.78741, -4.71098e-01, 2.66936e+00, 1.27815e+01, -4.67151e+01, -2.06214e+01, 2.00188e+02, -1.80526e+02),
    8: (-4.63064, -7.43753e-01, 2.38508e+00, -4.84594e+00, 6.51141e+00, -5.70721e+00, 5.79936e+00, -4.08736e+00),
    9: (-7.27453, -8.63879e-01, 2.63994e+00, -6.44965e+00, 1.0286e+01, -1.01112e+01, 5.46982e+00, -1.22588e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8878975B2/embodiment-8")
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
