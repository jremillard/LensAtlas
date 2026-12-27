"""US12571990B2/embodiment-2: wide-angle lens, 6 elements, 1.76 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1.76 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.1161, 0.362, (1.566, 37.4)),  # 1
    (-2.9192, 0.561, None),
    (INF, -0.347, None),
    (1.8585, 0.423, (1.722, 15.6)),
    (2.2943, 0.396, None),  # 5
    (INF, -0.044, None),  # 6: stop
    (2.4384, 0.805, (1.544, 56)),
    (-2.1569, -0.176, None),
    (INF, 0.305, None),
    (-6.9717, 0.261, (1.68, 18.2)),  # 10
    (-5.101, 0.043, None),
    (-1.6998, 0.667, (1.544, 56)),
    (-1.3348, 0.108, None),
    (0.8465, 0.403, (1.544, 56)),
    (0.682, 0.7, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.00651, 1.0940579e+00, -2.07077931e+00, 3.27125857e+00, -3.99994565e+00, 3.70170152e+00, -2.57304351e+00, 1.33720906e+00, -5.15385146e-01, 1.44955438e-01, -2.88763747e-02, 3.85721638e-03, -3.09758952e-04, 1.13017094e-05, 0.0),
    2: (1.17268, 1.25004428e+00, -9.03699286e-01, -7.27323252e+00, 4.16755924e+01, -1.20124302e+02, 2.20712025e+02, -2.69811041e+02, 2.17956728e+02, -1.11164145e+02, 3.20643029e+01, -3.82660373e+00, -6.19533882e-02, 0.0, 0.0),
    4: (0.37214, 3.63765672e-01, -1.28348308e+00, 3.44312534e+00, -6.93654204e+00, 1.25062698e+01, -1.98586764e+01, 2.34194093e+01, -1.62377369e+01, 4.69661649e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.664096, 1.94206867e-01, -3.57871932e-01, 8.33049297e-01, 2.22700984e+01, -1.78557234e+02, 6.42477913e+02, -1.23003878e+03, 1.2100683e+03, -4.79158167e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.44169, -9.3134655e-02, 5.03421772e+00, -9.45296736e+01, 1.04872852e+03, -7.21671138e+03, 3.10650294e+04, -8.13646296e+04, 1.18482521e+05, -7.35129971e+04, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (2.6823, -1.86515847e-01, -2.34811696e+00, 2.93099838e+01, -1.91531044e+02, 7.61842478e+02, -1.90007729e+03, 2.87855139e+03, -2.4083701e+03, 8.49816691e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.831717, -2.81770718e-01, -5.37017717e+00, 4.39182077e+01, -1.74981754e+02, 3.49193917e+02, -1.21024774e+02, -9.94539105e+02, 2.2094794e+03, -1.95608029e+03, 6.5295902e+02, 0.0, 0.0, 0.0, 0.0),
    11: (-1.2452, 2.24605813e+00, -1.88333989e+01, 8.74621517e+01, -2.67970432e+02, 5.70570961e+02, -8.60912099e+02, 9.20609348e+02, -6.83720044e+02, 3.35472436e+02, -9.7584722e+01, 1.26948922e+01, 0.0, 0.0, 0.0),
    12: (0.261976, 3.61989221e+00, -2.24097112e+01, 9.10032439e+01, -2.5583366e+02, 5.1448273e+02, -7.5238424e+02, 8.02660513e+02, -6.18000111e+02, 3.33973925e+02, -1.19949691e+02, 2.56516618e+01, -2.46543715e+00, 0.0, 0.0),
    13: (-0.98951, 1.92673304e-01, -1.62214341e+00, 9.76160649e+00, -3.50119566e+01, 8.1438644e+01, -1.27959546e+02, 1.39308572e+02, -1.0648941e+02, 5.72642823e+01, -2.14214253e+01, 5.41289814e+00, -8.70351984e-01, 7.87649926e-02, -2.93629588e-03),
    14: (-0.99963, -6.86401019e-01, 3.53122343e-01, 3.8651716e-01, -1.64545984e+00, 2.67210084e+00, -2.60260738e+00, 1.65545535e+00, -7.0983406e-01, 2.06929783e-01, -4.0491834e-02, 5.09729967e-03, -3.73457372e-04, 1.21151527e-05, 0.0),
    15: (-1.0015, -8.25519888e-01, 8.33100684e-01, -7.47353875e-01, 5.23414079e-01, -2.6396991e-01, 8.6434051e-02, -1.29322851e-02, -2.68028465e-03, 2.0293272e-03, -5.37951161e-04, 7.85576115e-05, -6.23602764e-06, 2.10580226e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12571990B2/embodiment-2")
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
