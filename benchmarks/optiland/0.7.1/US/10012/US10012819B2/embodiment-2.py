"""US10012819B2/embodiment-2: miniature camera lens, 6 elements, 5.667 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.667 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.02, None),  # 1: stop
    (8.14694823, 0.461, (1.545, 55.96)),
    (31.33240432, 0.0, None),
    (INF, 0.207, None),
    (-39.24580506, 0.809, (1.545, 55.96)),  # 5
    (-4.31914224, 0.105, None),
    (15.96358944, 0.375, (1.661, 20.36)),
    (5.374466802, 0.5, None),
    (5.662422923, 0.45, (1.545, 55.96)),
    (5.661253651, 0.741, None),  # 10
    (-3.496727389, 1.517, (1.545, 55.96)),
    (-2.28630812, 0.1, None),
    (2.414628916, 1.133, (1.636, 23.89)),
    (1.806610347, 1.367, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.119, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-63.15435, 1.58627e-04, -1.191452e-02, 6.45053e-03, -3.732932e-03, 1.308266e-03, -2.229222e-04, 1.652701e-05, 1.181649e-09),
    3: (0.0, -2.368348e-02, -1.078758e-03, -2.588972e-03, 3.526489e-03, -1.793383e-03, 4.937559e-04, -5.233901e-05, 0.0),
    5: (0.0, -1.092011e-02, -3.429491e-03, 2.683005e-03, -5.408633e-04, 4.969253e-05, 0.0, 0.0, 0.0),
    6: (0.0, 1.108042e-02, -1.365511e-02, 4.756107e-03, -1.056667e-03, 9.279531e-05, 0.0, 0.0, 0.0),
    7: (0.0, 3.705791e-04, -6.772175e-03, 8.849454e-04, -2.728635e-05, -6.979825e-05, 2.512615e-05, -2.405491e-06, 0.0),
    8: (-12.26717, -7.437035e-03, 4.739706e-03, -2.986511e-03, 8.19348e-04, -1.212133e-04, 9.729803e-06, -3.504388e-07, 0.0),
    9: (0.0, -2.275569e-02, -5.437594e-03, 2.8005e-03, -7.357021e-04, 1.232176e-04, -1.111049e-05, 4.087054e-07, 0.0),
    10: (0.0, -4.778869e-03, -1.001399e-02, 4.483397e-03, -1.228543e-03, 2.1258e-04, -2.195901e-05, 9.824664e-07, 0.0),
    11: (-7.447554, 1.376608e-02, -7.795028e-03, 2.889468e-03, -7.116912e-04, 1.157823e-04, -1.173631e-05, 5.183467e-07, 0.0),
    12: (-1.567197, -2.237141e-03, -2.764406e-03, 1.042023e-03, -2.513818e-04, 3.632265e-05, -2.615887e-06, 7.628153e-08, 0.0),
    13: (-1.759979, -1.184314e-02, -6.294625e-04, 2.574813e-04, -2.97019e-05, 1.753548e-06, -5.325902e-08, 6.546812e-10, 0.0),
    14: (-0.9398835, -3.375194e-02, 2.967454e-03, -2.034387e-04, 9.247636e-06, -2.646404e-07, 4.27208e-09, -2.972307e-11, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10012819B2/embodiment-2")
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
