"""US10838173B2/embodiment-2: miniature camera lens, 7 elements, 5.32 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.32 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.455, None),  # 1: stop
    (2.64, 0.735, (1.545, 56.1)),
    (18.204, 0.03, None),
    (3.26, 0.3, (1.669, 19.5)),
    (2.298, 0.436, None),  # 5
    (INF, 0.181, None),
    (8.275, 0.325, (1.669, 19.5)),
    (4.935, 0.109, None),
    (7.2, 0.664, (1.544, 56)),
    (-35.686, 0.502, None),  # 10
    (-6.314, 0.431, (1.566, 37.4)),
    (-16.97, 0.031, None),
    (1.573, 0.415, (1.544, 56)),
    (2.578, 0.794, None),
    (2.366, 0.435, (1.534, 55.9)),  # 15
    (1.387, 0.7, None),
    (INF, 0.15, (1.517, 64.2)),
    (INF, 0.405, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.099255, -1.3108e-03, -2.7609e-04, -6.2768e-04, -3.9745e-04, 3.3846e-04, -9.3445e-05, 0.0),
    3: (86.792, -9.3343e-03, -7.6631e-03, 1.3987e-02, -9.4234e-03, 2.8278e-03, -3.4969e-04, 0.0),
    4: (-16.329, 2.7727e-02, -3.8543e-02, 3.4984e-02, -1.6109e-02, 3.7863e-03, -3.3899e-04, 0.0),
    5: (-3.4656, 7.2364e-03, -9.7762e-03, 9.6887e-03, -2.7215e-03, -2.2295e-04, 1.6251e-04, 0.0),
    7: (-88.8, -1.1839e-02, -1.9481e-02, 1.1607e-02, -9.5789e-03, 3.1233e-03, -2.6327e-04, 0.0),
    8: (-13.982, -1.4976e-02, -3.4361e-02, 3.319e-02, -1.9239e-02, 5.6472e-03, -5.9785e-04, 0.0),
    9: (-90.0, 2.2148e-02, -5.9104e-02, 4.608e-02, -1.7285e-02, 3.3176e-03, -2.5978e-04, 0.0),
    10: (-90.0, -6.2317e-04, -1.5478e-02, -4.0248e-03, 7.5235e-03, -2.5529e-03, 2.7637e-04, 0.0),
    11: (-0.68173, 9.9474e-02, -8.6421e-02, 5.7459e-02, -3.1899e-02, 1.0779e-02, -1.9069e-03, 1.3437e-04),
    12: (18.122, -6.451e-02, 4.9816e-02, -2.1093e-02, 2.5766e-03, 5.3892e-04, -1.5571e-04, 1.0165e-05),
    13: (-5.233, 3.3669e-02, -2.7085e-02, 8.9926e-04, 1.372e-03, -3.8526e-04, 4.8768e-05, -2.3823e-06),
    14: (-0.76024, 5.152e-02, -5.7553e-02, 1.8283e-02, -3.3439e-03, 3.6378e-04, -2.1481e-05, 5.2214e-07),
    15: (-9.2899, -1.5229e-01, 5.1288e-02, -1.0724e-02, 1.5231e-03, -1.3635e-04, 6.8116e-06, -1.4396e-07),
    16: (-4.8562, -9.8297e-02, 3.3152e-02, -8.025e-03, 1.2379e-03, -1.1339e-04, 5.6202e-06, -1.1575e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-2")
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
