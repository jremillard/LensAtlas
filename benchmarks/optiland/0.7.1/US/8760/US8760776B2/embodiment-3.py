"""US8760776B2/embodiment-3: miniature camera lens, 4 elements, 1.83 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.83 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.078, None),  # 1: stop
    (0.72463, 0.343, (1.544, 55.9)),
    (-100.0, 0.066, None),
    (-2.56926, 0.2, (1.634, 23.8)),
    (3.4346, 0.174, None),  # 5
    (-1.61498, 0.4, (1.544, 55.9)),
    (-0.37054, 0.03, None),
    (-57.9336, 0.204, (1.544, 55.9)),
    (0.4288, 0.3, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.370606, 2.19841e-01, -1.86193e+00, 2.26117e+01, -1.21274e+02, 0.0, 0.0, 0.0),
    3: (50.0, -3.3878e-01, -6.06126e+00, -2.60398e+00, -4.85774e+01, 0.0, 0.0, 0.0),
    4: (-85.5572, -9.26431e-01, -3.84226e+00, -2.84407e+01, 1.88018e+02, -3.98092e+02, 0.0, 0.0),
    5: (45.7407, 5.99411e-01, -3.8088e+00, 9.70473e+00, 0.0, 0.0, 0.0, 0.0),
    6: (10.639, 6.43464e-01, 1.36802e+00, 3.25201e+01, -3.82892e+02, 1.6981e+03, -3.50412e+03, 2.67828e+03),
    7: (-4.02058, -5.89641e-01, 1.47079e+00, 1.66711e+01, -4.574e+01, -2.93148e+01, 1.80996e+02, -1.48883e+02),
    8: (1.0, -7.45617e-01, 2.44634e+00, -4.27448e+00, 6.21852e+00, -7.00715e+00, 4.72589e+00, -1.3508e+00),
    9: (-8.00044, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8760776B2/embodiment-3")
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
