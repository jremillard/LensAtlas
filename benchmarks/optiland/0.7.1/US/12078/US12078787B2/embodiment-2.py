"""US12078787B2/embodiment-2: telephoto lens, 5 elements, 22.65 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 22.65 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.931, 2.1, (1.545, 56.1)),  # 1
    (-49.501, 0.08, None),
    (29.237, 1.14, (1.544, 56)),
    (5532.41, 0.061, None),
    (13.387, 2.04, (1.669, 19.5)),  # 5
    (5.75, 0.63, None),
    (INF, 1.346, None),  # 7: stop
    (-3.461, 1.423, (1.544, 56)),
    (-3.696, 0.1, None),
    (15.929, 1.011, (1.679, 18.4)),  # 10
    (17.906, 12.644, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.148, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.71433, -7.3747e-05, 1.522e-05, 4.6101e-07, -3.1339e-08, -2.824e-09, 1.5785e-10),
    2: (50.0, -1.5804e-03, 5.5376e-04, -6.9842e-05, 4.0945e-06, -1.1814e-07, 1.4708e-09),
    3: (-14.552, -8.5282e-04, 3.9773e-04, -4.6094e-05, 1.3853e-06, 1.9122e-08, -1.0083e-09),
    4: (99.0, 7.863e-04, -5.6984e-05, 2.0659e-05, -4.0364e-06, 2.5206e-07, -5.2301e-09),
    5: (-36.695, -2.809e-04, 3.2569e-05, -4.5307e-07, -2.4342e-06, 2.3804e-07, -6.7003e-09),
    6: (-1.5332, -3.2375e-03, 3.1821e-04, -5.3124e-05, -1.3794e-06, 6.1168e-07, -2.7793e-08),
    8: (-0.052879, 8.5702e-03, -9.6858e-05, -6.275e-06, -4.3138e-06, 8.6704e-07, -3.2439e-08),
    9: (-2.5255, 6.0099e-04, 2.7421e-04, -6.0222e-05, 3.8035e-06, -4.7167e-08, -2.4646e-09),
    10: (6.294, -6.0479e-03, 6.1628e-04, -5.619e-05, 5.8305e-07, 2.2792e-08, 1.5383e-09),
    11: (-21.745, -6.8521e-03, 8.1173e-04, -6.7211e-05, 1.0914e-06, 1.1745e-07, -4.3611e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-2")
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
