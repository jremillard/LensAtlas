"""US10025072B2/embodiment-2: wide-angle lens, 6 elements, 2.2 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.2 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.382, 0.227, (1.545, 56)),  # 1
    (2.447, 0.019, None),
    (INF, 0.033, None),  # 3: stop
    (2.363, 0.371, (1.544, 55.9)),
    (-4.876, -0.084, None),  # 5
    (INF, 0.294, None),
    (-13.688, 0.21, (1.639, 23.5)),
    (8.911, 0.106, None),
    (-1.695, 0.654, (1.544, 55.9)),
    (-0.706, 0.03, None),  # 10
    (-1.585, 0.3, (1.66, 20.4)),
    (-3.098, 0.03, None),
    (0.694, 0.35, (1.544, 55.9)),
    (0.5, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.3189, -2.26e-01, 2.6041e-01, -1.9313e+00, 2.6804e+00, 0.0, 0.0, 0.0),
    2: (-20.713, -4.5121e-01, -2.2161e-01, -8.1567e-01, 5.1197e+00, 0.0, 0.0, 0.0),
    4: (-3.7225, -4.5361e-01, 1.1137e+00, -8.9193e+00, 2.9803e+01, -2.8316e+01, 0.0, 0.0),
    5: (-1.0, -3.1427e-01, -3.5937e-01, -2.0307e-01, 1.2992e+00, -6.5211e-01, 0.0, 0.0),
    7: (-90.0, -7.4883e-01, -2.3652e-01, -7.1075e+00, 1.9757e+01, -1.9017e+01, 6.2666e+00, 0.0),
    8: (-43.405, -3.3496e-01, 1.021e-01, -7.5052e-01, 1.0186e+00, -4.1478e-01, 4.4348e-02, 0.0),
    9: (-56.444, -1.4649e+00, 6.4751e+00, -1.5247e+01, 1.9923e+01, -1.4145e+01, 5.0182e+00, -6.889e-01),
    10: (-1.5416, -1.0319e-01, 3.7528e-01, -1.5876e+00, 2.1675e+00, -9.7154e-01, 3.8604e-02, 4.1251e-02),
    11: (-1.0, 1.2804e+00, -2.1457e+00, 2.0528e+00, -1.1953e+00, 4.1316e-01, -8.0502e-02, 6.8445e-03),
    12: (-24.531, 9.4733e-01, -1.6235e+00, 1.4534e+00, -7.7134e-01, 2.3936e-01, -3.9781e-02, 2.6988e-03),
    13: (-3.1858, -6.6469e-02, -1.2648e-01, 1.1127e-01, -6.4018e-02, 2.6472e-02, -5.7869e-03, 4.7275e-04),
    14: (-3.0884, -7.4584e-02, -5.4466e-02, 6.6068e-02, -3.2286e-02, 8.0794e-03, -1.0055e-03, 4.9285e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10025072B2/embodiment-2")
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
