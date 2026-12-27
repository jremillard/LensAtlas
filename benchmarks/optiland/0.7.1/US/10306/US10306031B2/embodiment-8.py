"""US10306031B2/embodiment-8: miniature camera lens, 4 elements, 8.86 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 8.86 / 2.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 1.9, None),  # 1
    (INF, 2.4, None),
    (INF, -0.09, None),
    (2.483, 1.727, (1.545, 56)),
    (-7.182, 0.05, None),  # 5
    (INF, 0.136, None),  # 6: stop
    (-2.297, 0.576, (1.614, 26)),
    (15.616, 0.358, None),
    (6.044, 0.812, (1.639, 23.5)),
    (-4.521, 0.261, None),  # 10
    (-1.289, 0.351, (1.614, 26)),
    (-2.179, 3.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.831, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-0.42827, -8.1855e-04, 7.6709e-04, -2.2094e-03, 8.1352e-04, -2.2251e-04, 0.0, 0.0),
    5: (17.769, 5.0208e-02, -2.8636e-02, -9.7261e-03, 1.2392e-02, -3.8958e-03, 4.6079e-04, 0.0),
    7: (-1.1983, 2.0001e-01, -1.6276e-01, 1.0328e-01, -4.6509e-02, 1.3348e-02, -1.6912e-03, 0.0),
    8: (-56.857, 1.1332e-01, -7.9052e-02, 2.253e-02, 4.0573e-02, -4.0054e-02, 1.242e-02, 0.0),
    9: (-9.4644, -7.5275e-02, 7.0534e-03, -7.1498e-02, 8.2798e-02, -5.3872e-02, 1.5338e-02, 0.0),
    10: (2.9321, -6.5708e-02, 3.4154e-02, -7.2035e-02, 6.8008e-02, -3.2882e-02, 7.2817e-03, 0.0),
    11: (-0.55254, 9.8558e-02, 4.0108e-02, -1.131e-01, 1.0803e-01, -5.8706e-02, 1.8158e-02, -2.1764e-03),
    12: (0.16007, 9.2825e-02, 7.4553e-03, -4.097e-02, 3.2192e-02, -1.4755e-02, 3.8475e-03, -4.2328e-04),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 7, 3: 9, 4: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-8")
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
