"""US12710621B2/embodiment-6: wide-angle lens, 4 elements, 1.98 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.98 / 2.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.119, None),  # 1: stop
    (0.7578, 0.261, (1.534, 56)),
    (1.9534, 0.064, None),
    (INF, 0.096, None),
    (-4.8127, 0.158, (1.669, 19.5)),  # 5
    (66.6667, 0.12, None),
    (-1.8695, 0.255, (1.551, 44.8)),
    (-0.8628, 0.242, None),
    (INF, 0.552, None),
    (4.1105, 0.226, (1.534, 56)),  # 10
    (0.7691, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0297253, -3.1538583e-01, 1.49049146e+01, -2.76162238e+02, 2.87906423e+03, -1.64630783e+04, 4.40062417e+04, -1.10932794e+04, -1.29499699e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.42256, -2.09245678e-01, 1.18037005e+01, -5.07090219e+02, 1.0892142e+04, -1.35958952e+05, 9.65130977e+05, -3.62218438e+06, 5.55323516e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.59943, -1.54925841e+00, 3.18951034e+01, -1.70421698e+03, 5.21599552e+04, -9.82057985e+05, 1.16424061e+07, -8.71651709e+07, 3.99195276e+08, -1.01874202e+09, 1.10686793e+09, 0.0, 0.0, 0.0),
    6: (-98.7323, -9.42501615e-01, 1.03485009e+00, 2.39209608e+02, -8.42043447e+03, 1.47001874e+05, -1.54645355e+06, 1.03911419e+07, -4.48959422e+07, 1.20624155e+08, -1.83014772e+08, 1.19417126e+08, 0.0, 0.0),
    7: (2.68778, -1.65053829e-03, -1.46556225e+01, 4.79969093e+02, -8.76174966e+03, 1.02205361e+05, -7.76664662e+05, 3.90054577e+06, -1.2852741e+07, 2.66900806e+07, -3.16104876e+07, 1.6234811e+07, 0.0, 0.0),
    8: (-0.881532, -2.03154597e-01, 3.15403904e+00, -6.85232676e+01, 1.23358023e+03, -1.40532489e+04, 1.07202812e+05, -5.56844927e+05, 2.00712874e+06, -5.04759272e+06, 8.70182629e+06, -9.78936853e+06, 6.45645498e+06, -1.88800853e+06),
    10: (-28.3382, -2.07940207e+00, 5.01539657e+00, -9.45149374e+00, 1.39307748e+01, -1.44297066e+01, 1.01699835e+01, -4.84001326e+00, 1.52753612e+00, -3.04116571e-01, 3.36893505e-02, -1.34580385e-03, -4.11161259e-05, 0.0),
    11: (-0.996074, -2.32113805e+00, 6.41767747e+00, -1.429329e+01, 2.3595572e+01, -2.85858718e+01, 2.54072552e+01, -1.65479403e+01, 7.85158033e+00, -2.67420237e+00, 6.34905974e-01, -9.94512703e-02, 9.20790366e-03, -3.80407998e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12710621B2/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
