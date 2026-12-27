"""US8670189B2/embodiment-8: miniature camera lens, 4 elements, 2.76 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.76 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.18993, 0.541, (1.544, 55.9)),
    (-23.4361, 0.071, None),
    (-14.8603, 0.285, (1.634, 23.8)),
    (3.2262, 0.403, None),  # 5
    (-2.11024, 0.627, (1.544, 55.9)),
    (-0.63868, 0.125, None),
    (-95.0566, 0.378, (1.544, 55.9)),
    (0.71828, 0.3, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.104164, 1.03129e-03, -2.7803e-01, 7.26885e-01, -7.32175e-01, -2.42033e+00, -2.07534e-01, 0.0),
    3: (-3.40924, -2.37617e-01, -1.68202e-01, -2.2975e+00, 5.19435e+00, -7.67649e-01, -8.55957e+00, 0.0),
    4: (-9.04052, -1.83454e-01, -4.07206e-01, -1.60271e+00, 7.08181e+00, -7.7018e+00, 0.0, 0.0),
    5: (-1.0, 1.96165e-01, -4.11771e-01, 8.90982e-01, 9.67101e-02, -3.43454e-01, 0.0, 0.0),
    6: (-1.36384, 1.97473e-01, -1.82217e+00, 6.68363e+00, -1.58037e+01, 2.06755e+01, -1.24862e+01, 2.46138e+00),
    7: (-4.01256, -4.23173e-01, 4.44888e-01, -5.38065e-01, 7.49149e-02, 7.20128e-01, -6.48031e-01, 1.77124e-01),
    8: (-1.0, -3.20864e-01, 3.4598e-02, 1.86685e-01, -9.17993e-02, -1.64712e-02, 1.43374e-02, -1.75189e-03),
    9: (-6.74569, -2.48962e-01, 2.07473e-01, -1.59797e-01, 8.8647e-02, -3.27987e-02, 6.98729e-03, -6.64749e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8670189B2/embodiment-8")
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
