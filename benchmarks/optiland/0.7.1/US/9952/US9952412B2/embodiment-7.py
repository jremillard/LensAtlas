"""US9952412B2/embodiment-7: wide-angle lens, 6 elements, 1.67 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.67 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.319, 0.721, (1.545, 56.1)),  # 1
    (1.762, 0.453, None),
    (3.048, 0.41, (1.66, 20.4)),
    (3.493, 0.114, None),
    (INF, 0.009, None),  # 5: stop
    (6.955, 0.569, (1.544, 56)),
    (-1.528, 0.065, None),
    (2.321, 0.63, (1.544, 56)),
    (-1.405, 0.04, None),
    (-4.093, 0.35, (1.639, 23.5)),  # 10
    (2.139, 0.736, None),
    (1.541, 0.436, (1.639, 23.5)),
    (1.318, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.213, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.2747, 1.5183e-01, -7.6713e-02, 2.931e-02, -6.8975e-03, 9.1452e-04, -5.0591e-05, 0.0),
    2: (-56.686, 1.0988e+00, -3.1546e+00, 9.3066e+00, -1.781e+01, 1.9282e+01, -8.6743e+00, 0.0),
    3: (-30.248, -5.7658e-02, -2.5882e-01, 2.5328e-01, -1.0432e+00, 9.3518e-01, 0.0, 0.0),
    4: (-44.74, 2.0652e-01, -8.1909e-01, 8.8727e+00, -3.6092e+01, 5.9982e+01, 0.0, 0.0),
    6: (-43.238, 2.794e-03, 2.5571e-01, 2.1706e-01, -9.8652e+00, 4.1625e+01, -5.4744e+01, 0.0),
    7: (2.2193, -8.6366e-01, 3.1182e+00, -7.9401e+00, 1.2849e+01, -1.2081e+01, 4.6325e+00, 0.0),
    8: (-82.123, -2.4013e-01, 5.8978e-01, -6.1712e-01, 3.7789e-01, -1.5523e+00, 2.9434e+00, -1.6792e+00),
    9: (-2.6774, 1.7757e-01, -8.0129e-01, 9.4334e-01, -8.5814e-01, 6.2939e-02, 5.6224e-01, -1.3554e-01),
    10: (10.566, -1.2579e-01, 1.6152e+00, -8.4132e+00, 2.0959e+01, -3.1634e+01, 2.5406e+01, -8.0307e+00),
    11: (-43.326, 1.0363e-01, 1.3688e-01, -6.1946e-01, 7.5505e-01, -4.5434e-01, 1.3946e-01, -1.75e-02),
    12: (-10.582, -5.2009e-02, -2.4741e-01, 2.2531e-01, -8.1391e-02, 1.3562e-02, -7.8947e-04, -1.6238e-05),
    13: (-4.6002, -8.7143e-02, -5.6008e-02, 8.0135e-02, -4.3424e-02, 1.2055e-02, -1.6873e-03, 9.4402e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952412B2/embodiment-7")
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
