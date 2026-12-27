"""US9207435B2/embodiment-10: miniature camera lens, 5 elements, 3.63 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.63 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.278, None),  # 1: stop
    (1.314, 0.514, (1.544, 55.9)),
    (25.705, 0.048, None),
    (15.628, 0.2, (1.639, 23.5)),
    (2.48, 0.446, None),  # 5
    (13.499, 0.314, (1.53, 55.8)),
    (31.104, 0.448, None),
    (6.252, 0.405, (1.53, 55.8)),
    (4.268, 0.122, None),
    (1.865, 0.956, (1.544, 55.9)),  # 10
    (1.391, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11642, -1.4044e-02, 1.2828e-01, -4.0184e-01, 5.6647e-01, -2.4428e-01, -1.0845e-01, 0.0),
    3: (-1.0, -3.5337e-02, -1.4801e-01, 1.1241e+00, -2.3674e+00, 1.9963e+00, -6.6675e-01, 0.0),
    4: (-29.797, -1.0558e-01, 1.1951e-01, 7.7335e-01, -2.0966e+00, 1.785e+00, -4.1662e-01, 0.0),
    5: (-6.2612, 1.4503e-02, 2.3218e-01, -2.6046e-02, -5.7589e-02, -2.7838e-01, 6.0278e-01, 0.0),
    6: (-18.431, -1.7472e-01, -1.7634e-01, -1.8589e-01, 3.1979e+00, -8.8977e+00, 1.0139e+01, -4.1666e+00),
    7: (-1.0, -1.5774e-01, -2.3956e-02, -8.2036e-01, 2.9812e+00, -4.5519e+00, 3.3065e+00, -9.0885e-01),
    8: (-1.0, 2.9947e-01, -6.9723e-01, 7.718e-01, -5.9257e-01, 2.6603e-01, -6.0995e-02, 5.591e-03),
    9: (-1.0, 8.6214e-02, -1.6948e-01, 1.1392e-01, -5.9197e-02, 2.1072e-02, -4.1404e-03, 3.3067e-04),
    10: (-0.89508, -3.9527e-01, 2.5256e-01, -1.0098e-01, 2.6127e-02, -4.1766e-03, 3.7493e-04, -1.4541e-05),
    11: (-4.1394, -1.6898e-01, 1.099e-01, -5.4908e-02, 1.762e-02, -3.3524e-03, 3.4178e-04, -1.4256e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207435B2/embodiment-10")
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
