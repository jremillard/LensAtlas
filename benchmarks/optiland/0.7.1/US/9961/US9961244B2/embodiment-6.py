"""US9961244B2/embodiment-6: miniature camera lens, 7 elements, 5.65 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.65 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.017, 0.733, (1.53, 55.8)),  # 1
    (3.872, 3.471, None),
    (-4.524, 1.858, (1.65, 21.5)),
    (-5.554, 0.308, None),
    (4.486, 2.682, (1.544, 55.9)),  # 5
    (-7.418, -0.313, None),
    (INF, 1.216, None),  # 7: stop
    (8.59, 0.8, (1.65, 21.5)),
    (2.339, 0.253, None),
    (4.236, 2.232, (1.544, 55.9)),  # 10
    (-30.303, 1.12, None),
    (5.284, 0.682, (1.639, 23.5)),
    (3.782, 0.433, None),
    (2.999, 0.8, (1.544, 55.9)),
    (3.417, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.427, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.7624, 9.8994e-05, 1.7283e-05, -2.4142e-06, 1.104e-07, 0.0, 0.0),
    2: (0.2765, -7.0533e-04, -1.0856e-05, -9.5119e-06, -1.0021e-07, 0.0, 0.0),
    3: (0.90903, -1.3888e-05, 1.0224e-04, -5.9078e-06, 3.2759e-06, 0.0, 0.0),
    4: (-0.47608, 1.6069e-04, 5.815e-06, 5.7601e-06, 2.2503e-07, 0.0, 0.0),
    5: (-0.53756, 4.1987e-04, -7.8327e-05, 1.2788e-05, -1.7115e-06, 0.0, 0.0),
    6: (-2.5878, -3.9565e-04, 8.957e-05, -2.8403e-05, 1.3379e-06, 0.0, 0.0),
    8: (3.882, -1.9906e-02, 3.4579e-03, -5.7024e-04, 3.9433e-05, 0.0, 0.0),
    9: (-3.2864, -5.1073e-03, 2.3155e-03, -2.6075e-04, 1.4222e-05, 0.0, 0.0),
    10: (-3.5622, -7.9787e-04, 7.6914e-04, 1.6727e-04, -2.1853e-05, 0.0, 0.0),
    11: (33.595, -5.8316e-03, 8.8615e-04, -3.9289e-05, 8.195e-06, 0.0, 0.0),
    12: (2.3987, -2.4176e-02, -1.8414e-03, 2.9275e-04, -1.056e-04, 1.8131e-05, -9.6336e-07),
    13: (0.45894, -3.7826e-02, 3.4932e-03, -8.2686e-04, 1.5947e-04, -1.5647e-05, 6.0943e-07),
    14: (-5.4318, -2.3004e-02, 7.465e-04, 8.4957e-04, -1.5533e-04, 1.1378e-05, -3.2688e-07),
    15: (-0.60232, -3.7079e-02, 3.3858e-03, 1.0389e-04, -4.8198e-05, 3.6992e-06, -1.0987e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9961244B2/embodiment-6")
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
