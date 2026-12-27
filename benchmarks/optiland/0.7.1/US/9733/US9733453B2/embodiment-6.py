"""US9733453B2/embodiment-6: miniature camera lens, 6 elements, 4.96 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.96 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.977, 0.798, (1.544, 55.9)),  # 1
    (210.602, 0.103, None),
    (INF, -0.053, None),  # 3: stop
    (3.521, 0.24, (1.65, 21.4)),
    (1.831, 0.368, None),  # 5
    (76.853, 0.354, (1.639, 23.5)),
    (24.745, 0.335, None),
    (5.468, 0.602, (1.544, 55.9)),
    (-1331.867, 0.5, None),
    (-1.216, 0.349, (1.544, 55.9)),  # 10
    (-1.638, 0.133, None),
    (1.457, 0.75, (1.535, 55.7)),
    (1.386, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.707, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13178, 1.9976e-03, 1.197e-03, -2.3814e-03, 4.5295e-04, 3.7042e-04, -2.8191e-04, 0.0),
    2: (-30.0, -3.9903e-03, 1.1594e-02, -1.8666e-02, 1.7439e-02, -9.1321e-03, 1.8818e-03, 0.0),
    4: (2.7885, -7.8085e-02, 4.5122e-02, -1.9062e-02, -4.8633e-03, 1.6287e-02, -7.5118e-03, 0.0),
    5: (-4.2812, 1.3621e-02, 8.7693e-03, 1.3198e-02, -1.9415e-02, 1.5726e-02, 0.0, 0.0),
    6: (-30.0, -3.6605e-02, -9.1585e-03, 3.491e-02, -4.2167e-02, 2.5755e-02, -2.0368e-03, 0.0),
    7: (3.0, -6.5302e-02, 1.3803e-02, -2.0024e-03, 6.8109e-04, 4.5403e-03, 0.0, 0.0),
    8: (3.0, -5.1424e-02, -7.7752e-03, -1.0724e-03, -3.7094e-04, -1.9258e-04, 1.2504e-03, -4.1406e-04),
    9: (-1.0, 1.0582e-03, -1.8216e-02, 8.6852e-04, 1.5993e-03, -7.6727e-04, 1.0091e-04, -6.2844e-06),
    10: (-7.0246, -3.1688e-02, -1.5626e-02, 1.6227e-02, -3.8885e-03, 3.2471e-05, 9.0588e-05, 2.0624e-05),
    11: (-0.45586, 4.9501e-02, -1.8563e-02, 5.7093e-03, 1.3704e-03, -1.9421e-04, -1.2685e-04, 0.0),
    12: (-7.0986, -9.0946e-02, 3.5626e-02, -1.3815e-02, 3.749e-03, -6.5823e-04, 7.008e-05, -3.3853e-06),
    13: (-4.8321, -4.8811e-02, 1.3595e-02, -3.3652e-03, 5.1738e-04, -5.1433e-05, 3.0162e-06, -7.6161e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9733453B2/embodiment-6")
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
