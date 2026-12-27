"""US10241305B2/embodiment-5: miniature camera lens, 6 elements, 3.76 mm, f/1.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.76 / 1.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.471, None),  # 1: stop
    (1.609, 0.614, (1.545, 56.1)),
    (5.16, 0.238, None),
    (5.63, 0.23, (1.66, 20.4)),
    (2.776, 0.101, None),  # 5
    (INF, 0.088, None),
    (4.781, 0.474, (1.544, 56)),
    (-8.149, 0.112, None),
    (-6.339, 0.428, (1.66, 20.4)),
    (6.889, 0.176, None),  # 10
    (4.775, 0.659, (1.614, 26)),
    (-1.471, 0.235, None),
    (-5.627, 0.32, (1.584, 28.2)),
    (1.28, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.37534, 1.1327e-02, 1.4631e-02, -5.5183e-03, 9.6629e-03, -2.5729e-03, 1.9754e-03, 0.0),
    3: (-33.671, -1.8038e-02, -3.8154e-03, 1.1631e-01, -2.1617e-01, 1.8849e-01, -6.698e-02, 0.0),
    4: (-90.0, -2.18e-01, 1.1976e-01, 1.6643e-01, -3.5207e-01, 2.5379e-01, -7.6095e-02, 0.0),
    5: (-13.644, -2.2316e-01, 1.5365e-01, -4.7849e-03, 5.5366e-02, -1.6629e-01, 9.2783e-02, 0.0),
    7: (-19.892, -5.3211e-02, -9.8643e-02, -8.8624e-02, 4.1147e-01, -4.835e-01, 1.8633e-01, 0.0),
    8: (40.333, -6.1384e-02, -5.5804e-02, -5.8728e-02, 1.8222e-01, -1.6112e-01, 4.7679e-02, 0.0),
    9: (26.752, -2.6609e-01, 4.1089e-01, -8.9183e-01, 1.6359e+00, -1.788e+00, 1.0289e+00, -2.4131e-01),
    10: (-90.0, -2.9047e-01, 2.3593e-01, -3.5895e-01, 5.6493e-01, -5.0181e-01, 2.2218e-01, -3.7819e-02),
    11: (-7.8076, -6.0301e-02, 1.4583e-02, -3.545e-01, 5.8382e-01, -4.3338e-01, 1.5558e-01, -2.1579e-02),
    12: (-6.7798, 1.2898e-01, -1.668e-01, -1.9075e-02, 1.0642e-01, -5.5772e-02, 1.1775e-02, -9.1599e-04),
    13: (-63.551, -1.5906e-01, -9.8366e-02, 1.1967e-01, -3.0392e-02, -6.4868e-04, 1.1766e-03, -1.1807e-04),
    14: (-7.7097, -1.6541e-01, 8.9961e-02, -3.3577e-02, 8.4557e-03, -1.4034e-03, 1.3221e-04, -5.0776e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10241305B2/embodiment-5")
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
