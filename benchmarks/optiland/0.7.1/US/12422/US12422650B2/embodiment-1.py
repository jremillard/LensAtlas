"""US12422650B2/embodiment-1: miniature camera lens, 5 elements, 2.25 mm, f/2.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.25 / 2.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.9108, 0.785, (1.686, 18.4)),  # 1
    (1.8879, 0.5, None),
    (INF, 0.022, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.1, None),  # 5
    (INF, 0.03, None),
    (1.9645, 0.835, (1.544, 56)),
    (-1.8687, -0.33, None),
    (INF, 1.08, None),
    (-9.7276, 1.033, (1.686, 18.4)),  # 10
    (8.1979, 0.281, None),
    (-2.4115, 0.643, (1.534, 56)),
    (-3.929, 0.138, None),
    (3.987, 0.32, (1.614, 25.6)),
    (-4.484, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.381, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-23.4318, -9.9805636e-02, 1.8234516e-01, -8.8255735e-01, 2.4712806e+00, -3.9395586e+00, 3.4491798e+00, -1.4453295e+00, 1.7949499e-01, 0.0, 0.0),
    2: (-17.1974, 1.4898073e-01, -3.0978898e-01, -9.4691141e-01, 8.6907588e+00, -2.9142963e+01, 4.9133032e+01, -3.386012e+01, -3.5921953e-01, 0.0, 0.0),
    7: (-0.790612, -3.1461667e-02, 1.0575458e-01, -6.8341573e-01, 2.133063e+00, -3.9485913e+00, 4.5442874e+00, -3.2174497e+00, 1.2905098e+00, -2.2709907e-01, 0.0),
    8: (1.18091, 9.0526258e-02, 1.5436579e-02, -3.2915438e-01, 9.8980261e-01, -1.4449666e+00, 1.218094e+00, -5.9284085e-01, 1.5151716e-01, -1.5511153e-02, 0.0),
    10: (-90.0, 7.5868436e-02, -2.1228211e-01, 9.9579491e-02, -2.6342732e-01, 2.1375271e+00, -4.8877517e+00, 5.512363e+00, -3.4322478e+00, 1.130905e+00, -1.5374577e-01),
    11: (37.3779, 6.7308833e-02, 2.9302679e-01, 1.9821155e+00, -1.7565268e+01, 5.0364392e+01, -7.8533145e+01, 7.4223383e+01, -4.2503981e+01, 1.3559963e+01, -1.8466011e+00),
    12: (-90.0, -1.1782929e+00, 7.5163345e+00, -1.9855493e+01, 3.1052925e+01, -3.3408923e+01, 2.6790107e+01, -1.5934706e+01, 6.4805831e+00, -1.5603147e+00, 1.645289e-01),
    13: (7.73108, -2.5677679e+00, 1.14364e+01, -2.6434288e+01, 3.8460522e+01, -3.789926e+01, 2.6410906e+01, -1.3201684e+01, 4.5505638e+00, -9.5465594e-01, 8.9459348e-02),
    14: (1.82219, -2.1993791e+00, 8.765243e+00, -1.4353442e+01, -1.2508447e+01, 9.3814645e+01, -1.751946e+02, 1.7432934e+02, -1.001792e+02, 3.1391485e+01, -4.1571984e+00),
    15: (-21.3042, 3.106375e-02, 8.9722397e-01, -3.7882255e+00, 4.9972926e+00, -3.7618398e-01, -5.0009059e+00, 5.1701549e+00, -2.3519057e+00, 5.131868e-01, -4.2459373e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-1")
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
