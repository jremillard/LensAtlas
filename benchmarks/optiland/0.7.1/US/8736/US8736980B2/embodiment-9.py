"""US8736980B2/embodiment-9: wide-angle lens, 5 elements, 1.54 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.54 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.973, 0.702, (1.634, 23.8)),  # 1
    (-24.27, 0.288, None),
    (22.882, 0.23, (1.535, 56.3)),
    (6.941, 0.018, None),
    (INF, 0.125, None),  # 5: stop
    (2.371, 0.709, (1.544, 55.9)),
    (-0.636, 0.234, None),
    (-0.308, 0.23, (1.64, 23.3)),
    (-0.948, 0.03, None),
    (0.485, 0.533, (1.544, 55.9)),  # 10
    (1.006, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.2876, 1.0098e-01, -3.8508e-02, 7.5953e-03, 9.0579e-03, -6.1874e-03, 1.4047e-03, 0.0),
    2: (2.0, 1.506e-01, -7.5024e-02, -2.749e-01, 1.2773e+00, -1.8455e+00, 1.045e+00, 0.0),
    3: (-20.0, -7.2811e-01, -7.3121e-01, 1.6469e+01, -5.0129e+01, 3.5927e+01, 8.5776e-07, 0.0),
    4: (2.0, -1.2215e+00, -1.4354e+00, 7.019e+01, -3.6789e+02, 3.7781e+01, 4.2302e-08, 0.0),
    6: (-17.913, -9.0285e-01, 2.0984e+00, -4.0131e+01, 2.4721e+02, -6.365e+02, 8.1414e+02, 0.0),
    7: (-6.4354, -2.7812e+00, 8.2883e+00, -2.2114e+01, 3.4043e+01, -3.8393e+01, 3.5783e+01, 0.0),
    8: (-3.4325, -3.2196e+00, 1.9195e+01, -5.7235e+01, 9.6634e+01, -7.7242e+01, 1.514e+01, 0.0),
    9: (-0.20112, -7.3248e-01, 6.873e+00, -1.5884e+01, 2.0755e+01, -1.4793e+01, 4.4346e+00, 0.0),
    10: (-6.6643, 2.0636e-02, -4.6387e-01, 7.9176e-01, -8.0496e-01, 4.7192e-01, -1.4143e-01, 1.6762e-02),
    11: (-0.78604, -3.0108e-01, -2.0589e-01, 5.8891e-01, -6.0764e-01, 3.2692e-01, -9.1907e-02, 1.0594e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736980B2/embodiment-9")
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
