"""US9606328B2/embodiment-5: miniature camera lens, 7 elements, 4.74 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.74 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.0, 0.482, (1.544, 55.9)),  # 1
    (-82.116, 0.061, None),
    (3.56, 0.338, (1.544, 55.9)),
    (11.183, 0.024, None),
    (INF, 0.035, None),  # 5: stop
    (9.076, 0.255, (1.633, 23.4)),
    (3.074, 0.384, None),
    (10.131, 0.707, (1.544, 55.9)),
    (-7.643, 0.517, None),
    (-2.217, 0.435, (1.544, 55.9)),  # 10
    (-1.437, 0.05, None),
    (-15.244, 0.967, (1.633, 23.4)),
    (7.359, 0.478, None),
    (6.109, 0.442, (1.514, 56.8)),
    (1.9, 0.5, None),  # 15
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.5077, -1.1247e-02, -5.5906e-03, 8.3649e-03, -7.0208e-03, 3.0683e-03, -4.5265e-04, 0.0),
    2: (-1.0, -7.7199e-02, 9.9825e-02, -8.5199e-02, 4.4503e-02, -1.2041e-02, 1.3898e-03, 0.0),
    3: (-3.4665, -5.7049e-02, 6.9638e-02, -5.3569e-02, -2.6021e-02, 4.4256e-02, -1.4176e-02, 0.0),
    4: (-23.034, 2.1782e-02, -1.3086e-01, 9.7419e-02, -1.2158e-01, 1.4397e-01, -6.078e-02, 0.0),
    6: (21.153, 6.208e-03, -3.5537e-02, -1.1061e-02, 1.7559e-02, 3.8599e-02, -2.7582e-02, 0.0),
    7: (-9.3365, 9.0308e-03, 8.1557e-03, -5.6574e-04, -2.0858e-03, 3.4249e-07, 0.0, 0.0),
    8: (-90.0, -2.8978e-02, -1.0549e-02, -5.4052e-03, 3.6967e-03, -4.1886e-03, 0.0, 0.0),
    9: (22.354, -4.7325e-02, 7.7165e-03, -1.5716e-02, -1.2275e-02, 1.9078e-02, -8.359e-03, 1.1506e-03),
    10: (1.159, -3.4279e-02, 1.0867e-01, -9.5569e-02, 3.5766e-02, -2.5488e-03, -5.8676e-04, 0.0),
    11: (-5.6217, -7.6069e-02, 7.3412e-02, -5.1598e-02, 2.3723e-02, -5.4961e-03, 4.3247e-04, 0.0),
    12: (8.2775, 7.7159e-02, -1.1982e-01, 8.726e-02, -4.3408e-02, 1.2196e-02, -1.5072e-03, 0.0),
    13: (-69.068, -2.3245e-02, 9.9937e-03, -5.295e-03, 1.3288e-03, -1.5993e-04, 7.4386e-06, 0.0),
    14: (-2.7973, -1.8052e-01, 7.2566e-02, -1.9795e-02, 3.9063e-03, -5.0398e-04, 3.738e-05, -1.2134e-06),
    15: (-5.8349, -9.4898e-02, 4.028e-02, -1.321e-02, 2.7977e-03, -3.5299e-04, 2.4e-05, -6.7423e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-5")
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
