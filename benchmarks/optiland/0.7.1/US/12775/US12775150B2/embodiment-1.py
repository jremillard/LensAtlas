"""US12775150B2/embodiment-1: wide-angle lens, 6 elements, 1.91 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1.91 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-14.3721, 0.535, (1.639, 44.9)),  # 1
    (2.8028, 0.718, None),
    (INF, 0.34, None),
    (-2.5761, 0.866, (1.544, 56)),
    (-1.9776, 0.03, None),  # 5
    (1.7092, 0.463, (1.66, 20.4)),
    (1.5927, 0.211, None),
    (INF, -0.057, None),  # 8: stop
    (2.3313, 0.897, (1.544, 56)),
    (-1.1383, 0.039, None),  # 10
    (-95.0841, 0.366, (1.68, 18.2)),
    (2.0619, 0.223, None),
    (INF, 0.408, None),
    (2.9255, 0.543, (1.544, 56)),
    (2.1144, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-84.1722, 1.19009e-02, -6.05232e-04, -5.29441e-05, 8.28545e-06, -1.08847e-07, 4.23754e-10, 0.0, 0.0, 0.0),
    2: (0.651575, 1.27946e-02, -7.50497e-04, 3.87576e-03, -7.10745e-04, -1.18257e-12, 0.0, 0.0, 0.0, 0.0),
    4: (-4.75516, -4.3198e-02, 6.29029e-02, -4.4535e-02, 1.42837e-02, -1.97424e-03, 8.354e-06, 0.0, 0.0, 0.0),
    5: (-8.11289, 2.68298e-02, -2.6782e-02, 4.63024e-02, -6.68369e-02, 3.58518e-02, -6.51584e-03, 0.0, 0.0, 0.0),
    6: (-8.19736, 1.1331e-01, -1.92854e-01, 2.52276e-01, -5.95723e-01, 6.30614e-01, -2.254e-01, 0.0, 0.0, 0.0),
    7: (-6.62776, -1.9722e-01, 1.13599e+00, -5.61082e+00, 1.82544e+01, -3.18019e+01, 2.41624e+01, 7.93685e-13, 0.0, 0.0),
    9: (-0.0507675, -7.07072e-02, 1.62812e-01, 2.11144e-01, -3.23449e+00, 7.44997e+00, -4.97928e+00, 7.9385e-13, 0.0, 0.0),
    10: (-0.58493, -1.89709e-01, 1.51934e+00, -6.2684e+00, 1.29427e+01, -1.40957e+01, 6.39709e+00, 7.9385e-13, 0.0, 0.0),
    11: (88.7179, -5.88315e-01, 2.44595e+00, -1.03646e+01, 2.5726e+01, -3.92556e+01, 3.26502e+01, -1.11747e+01, 2.84592e-14, 0.0),
    12: (-21.1485, -6.97035e-02, 1.69364e-01, -3.38758e-01, 3.85838e-01, -2.49813e-01, 1.16658e-01, -3.26256e-02, 2.84592e-14, 0.0),
    14: (-0.749124, -2.72645e-01, 3.01664e-01, -3.76303e-01, 3.70541e-01, -2.42594e-01, 1.00769e-01, -2.55314e-02, 3.60922e-03, -2.18835e-04),
    15: (-0.559565, -2.41134e-01, 1.72002e-01, -1.28657e-01, 7.62496e-02, -3.32265e-02, 1.0144e-02, -2.0569e-03, 2.45059e-04, -1.27733e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12775150B2/embodiment-1")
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
