"""US12287532B2/embodiment-2: wide-angle lens, 6 elements, 2.47 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 2
EPD = 2.47 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.15, None),  # 1
    (INF, 0.061, None),  # 2: stop
    (8.0622, 0.398, (1.545, 56.1)),
    (-14.7703, 0.044, None),
    (INF, 0.107, None),  # 5
    (19.7149, 0.574, (1.544, 56)),
    (-2.776, -0.214, None),
    (INF, 0.293, None),
    (-51.239, 0.3, (1.68, 18.2)),
    (-27.2071, 0.258, None),  # 10
    (-1.3594, 0.648, (1.544, 56)),
    (-0.7199, 0.02, None),
    (-2.203, 0.285, (1.669, 19.5)),
    (-7.6699, 0.049, None),
    (0.7744, 0.369, (1.534, 56)),  # 15
    (0.5124, 0.85, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.216, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    3: (0.0, -1.48422672e-01, 9.97776878e-02, -8.62301941e-01, 1.70830738e+00, -9.45433877e-01, -1.26590771e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-99.0, -3.09041907e-01, -1.1303983e-01, -1.07237817e-02, 5.17994276e-01, -8.65718323e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.01977185e-01, -1.78248361e-02, -1.81401594e+00, 6.86926545e+00, -1.49765519e+01, 1.81233575e+01, -1.10067597e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.59806, -2.05802701e-01, -1.43608347e+00, 4.39920837e+00, -6.00885953e+00, 3.92787395e+00, -1.0866706e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (99.0, -4.2853257e-02, -1.86015219e+00, 3.49289992e+00, -2.42339537e-01, -6.32444342e+00, 7.80424818e+00, -3.72924885e+00, 6.36605482e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 2.12044763e-01, -1.45072374e+00, 2.6477445e+00, -2.57807843e+00, 1.4348789e+00, -4.30959071e-01, 5.34659326e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-2.48548, 1.1132622e-02, -7.41729595e-01, 1.54457327e+00, -1.29271782e+00, 5.56779129e-01, -1.22589993e-01, 1.08228337e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-2.95634, -3.87994721e-01, 6.52705023e-01, -1.18243468e+00, 1.65478807e+00, -1.39978873e+00, 6.76875321e-01, -1.69743426e-01, 1.69131023e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 6.04708569e-01, -1.20543825e+00, 3.28013083e+00, -7.43569543e+00, 1.18927109e+01, -1.35531444e+01, 1.12143399e+01, -6.79046561e+00, 2.998216e+00, -9.50508524e-01, 2.09762806e-01, -3.04505608e-02, 2.6021475e-03, -9.87768804e-05),
    14: (0.224011, 3.81931246e-01, -3.0648558e-01, 6.38178497e-02, 6.02995185e-02, -5.81061183e-02, 2.45121345e-02, -6.04091146e-03, 8.91031257e-04, -7.26925667e-05, 2.51326799e-06, 0.0, 0.0, 0.0, 0.0),
    15: (-4.99007, 1.5602066e-01, -3.39429608e-01, 3.23662088e-01, -2.19876261e-01, 9.71223336e-02, -2.70887624e-02, 4.76374799e-03, -5.14856611e-04, 3.13392391e-05, -8.2431364e-07, 0.0, 0.0, 0.0, 0.0),
    16: (-2.99401, -2.75789386e-02, -8.06749053e-03, -1.03896485e-02, 1.40411284e-02, -7.03582188e-03, 1.98537795e-03, -3.42322286e-04, 3.56416198e-05, -2.04813556e-06, 4.95952816e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 9, 4: 11, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287532B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
