"""US12613395B2/embodiment-4: wide-angle lens, 6 elements, 3.62 mm, f/1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.62 / 1.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.4189, 0.7, (1.619, 63.9)),  # 1
    (3.5071, 3.62, None),
    (-25.1389, 0.7, (1.619, 63.9)),
    (13.1452, 1.182, None),
    (-507.6142, 3.52, (1.822, 24)),  # 5
    (227.3132, 1.0, None),
    (INF, -0.158, None),  # 7: stop
    (29.0259, 2.423, (1.619, 63.9)),
    (-6.3828, 1.624, None),
    (INF, 1.611, None),  # 10
    (6.0369, 3.726, (1.619, 63.9)),
    (-5.6688, 0.107, None),
    (-5.0527, 0.781, (1.822, 24)),
    (-33.0945, 1.394, None),
    (INF, 0.9, (1.517, 64.2)),  # 15
    (INF, 3.471, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.883976, 4.18825e-04, -2.25991e-05, 4.45628e-07, -5.72177e-09, 4.12846e-11),
    2: (-0.924268, 2.10024e-03, 5.24029e-05, -4.89701e-07, 1.20714e-07, -7.21376e-09),
    3: (-49.9115, 1.54745e-03, -1.53464e-04, 2.00724e-05, -8.34355e-07, 8.15067e-09),
    4: (2.96739, 5.78138e-03, -2.73008e-04, 4.99801e-05, -3.58594e-06, 3.38399e-07),
    5: (99.0, 3.04818e-03, -1.94138e-04, -3.08655e-06, 1.46436e-06, -7.62976e-08),
    6: (-99.0, 5.5056e-03, -2.17785e-04, -1.67197e-06, 2.49895e-07, -1.96984e-09),
    8: (-46.8655, 3.7368e-03, -3.15696e-04, 1.68184e-05, -7.53809e-07, 2.52131e-08),
    9: (0.231215, -7.34828e-04, -1.09412e-05, 4.5111e-06, -4.97327e-07, 2.22443e-08),
    11: (-0.744228, -2.03196e-04, 2.68268e-05, -4.13167e-07, -1.29408e-08, -1.05439e-09),
    12: (-1.22812, -2.13772e-03, 4.70569e-04, -3.50695e-05, 1.39192e-06, -2.1158e-08),
    13: (-1.10639, 1.58994e-03, -1.21147e-05, -3.19657e-06, 4.98654e-07, -1.19867e-08),
    14: (-25.3506, 4.52e-03, -2.97708e-04, 1.83828e-05, -4.31454e-07, 9.76729e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12613395B2/embodiment-4")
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
