"""US10156704B1/embodiment-2: miniature camera lens, 7 elements, 4.031 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.031 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (4.153, 0.18, (1.7521, 25.05)),
    (1.78, 0.174, None),
    (2.499, 0.554, (1.5445, 55.99)),
    (-14.248, 0.03, None),  # 5
    (2.25, 0.461, (1.6713, 19.24)),
    (2.826, 0.557, None),
    (9.836, 0.43, (1.6713, 19.24)),
    (4.185, 0.258, None),
    (-17.745, 1.049, (1.5388, 56.07)),  # 10
    (-1.137, 0.02, None),
    (7.463, 0.423, (1.5388, 56.07)),
    (5.106, 0.1, None),
    (6.611, 0.613, (1.7292, 54.67)),
    (1.683, 1.154, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-14.798, -3.654e-02, 2.797e-03, 2.9236e-02, -5.0349e-04, -2.2987e-02, 1.0512e-02, 0.0),
    3: (-3.5357, -2.2235e-02, 2.1277e-02, 9.018e-03, 1.183e-02, 5.318e-03, -4.0806e-03, 0.0),
    4: (-2.5211, -1.9566e-02, -5.6267e-02, 1.8523e-03, 1.8962e-02, 4.7359e-03, -1.7567e-02, 0.0),
    5: (81.97, -6.5333e-02, -1.5585e-02, -2.8246e-02, -4.2591e-03, 1.5138e-02, 1.0026e-02, -1.8482e-02),
    6: (0.0, -9.5947e-03, 1.1829e-03, 1.0268e-03, -5.9319e-03, 7.0004e-04, 8.2889e-04, -1.4432e-03),
    7: (0.0, 3.1958e-03, 2.8789e-03, 2.0563e-04, -4.2802e-03, -6.1683e-03, -7.2062e-04, 2.8534e-04),
    8: (-9.412, -1.1153e-01, -5.6436e-03, -5.8615e-03, 8.4422e-03, 5.2948e-03, -8.8191e-05, -2.7303e-03),
    9: (7.3677, -6.8173e-02, -2.5137e-03, -3.7474e-05, -1.4281e-03, 5.6765e-05, 0.0, 0.0),
    10: (-167.4, 6.3799e-03, 1.6324e-02, -8.9376e-03, -1.7045e-04, 4.9906e-04, 0.0, 0.0),
    11: (-2.7885, -6.3589e-02, 1.6742e-02, -1.61e-03, 1.1971e-03, 0.0, 0.0, 0.0),
    12: (6.372, -1.8644e-02, 2.5547e-03, 1.6689e-04, -4.7355e-05, 0.0, 0.0, 0.0),
    13: (-1.2103, -2.2786e-03, -4.6407e-04, -6.2674e-05, -9.0762e-06, 0.0, 0.0, 0.0),
    14: (-1.7132, -5.9592e-04, -1.1053e-04, -1.1878e-05, -1.3155e-06, 0.0, 0.0, 0.0),
    15: (-7.1276, -7.1614e-03, 2.085e-03, -2.1573e-04, 0.0, 1.609e-02, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10156704B1/embodiment-2")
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
