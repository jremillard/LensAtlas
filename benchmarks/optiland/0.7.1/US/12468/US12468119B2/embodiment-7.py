"""US12468119B2/embodiment-7: wide-angle lens, 5 elements, 2.75 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.75 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.032, None),  # 1: stop
    (2.5659, 0.823, (1.603, 60.6)),
    (-10.2171, 0.077, None),
    (INF, 0.146, None),
    (6.2, 0.201, (1.669, 19.5)),  # 5
    (3.5128, 0.132, None),
    (-4.6694, 0.503, (1.566, 37.4)),
    (6.9394, 0.119, None),
    (1.4491, 0.588, (1.544, 56)),
    (-40.0, 0.139, None),  # 10
    (0.8419, 0.405, (1.534, 56)),
    (0.5807, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.192, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (1.47998, -6.44302195e-02, 8.4509316e-02, -6.446499939e-01, 1.61105339e+00, -2.024387236e+00, 8.821335935e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-99.0, -2.377954798e-01, -2.103678812e-01, 1.696868821e+00, -6.074473018e+00, 1.201759127e+01, -1.224406084e+01, 4.980586031e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.84245, -4.404170211e-01, -8.320143656e-01, 2.636237643e+00, -3.116831026e+00, 2.336987878e+00, -1.004426252e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-36.318, 9.943079026e-02, -1.83505256e+00, 6.542087913e+00, -1.470157025e+01, 2.289688965e+01, -2.384958483e+01, 1.465861759e+01, -3.925488074e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.734464, 2.739574604e-01, -4.908663874e-01, -6.02081218e-01, 9.917572508e+00, -4.13421528e+01, 9.540125983e+01, -1.340665007e+02, 1.133421643e+02, -5.26435841e+01, 1.027596608e+01, 0.0, 0.0, 0.0, 0.0),
    8: (16.1965, -4.364562602e-01, -4.031867189e-01, 4.91155422e+00, -1.76685919e+01, 3.798897193e+01, -5.337218526e+01, 4.954738827e+01, -2.938429387e+01, 1.008995807e+01, -1.520243533e+00, 0.0, 0.0, 0.0, 0.0),
    9: (-8.83207, -1.364066455e-02, -5.398828716e-01, 2.35694654e+00, -4.676733307e+00, 4.108275993e+00, 2.757323812e+00, -1.408063114e+01, 2.139771984e+01, -1.883571006e+01, 1.040544163e+01, -3.555002432e+00, 6.873164598e-01, -5.754517198e-02, 0.0),
    10: (-99.0, -1.290246091e+00, 5.95925582e+00, -1.873727182e+01, 4.36341082e+01, -7.153395309e+01, 8.205091222e+01, -6.676001139e+01, 3.895242531e+01, -1.632046502e+01, 4.857972315e+00, -9.999075275e-01, 1.348646135e-01, -1.068141344e-02, 3.745770575e-04),
    11: (-5.1785, -1.592830585e+00, 3.289736324e+00, -4.643513344e+00, 5.444745216e+00, -5.486939756e+00, 4.36816485e+00, -2.568397027e+00, 1.089518804e+00, -3.312255898e-01, 7.150714375e-02, -1.071644093e-02, 1.061778007e-03, -6.265084063e-05, 1.669774797e-06),
    12: (-2.44539, -9.535018434e-01, 2.042664496e+00, -2.925706861e+00, 2.977090339e+00, -2.211977475e+00, 1.214528559e+00, -4.956039819e-01, 1.504309095e-01, -3.377558755e-02, 5.52630123e-03, -6.397685994e-04, 4.960503926e-05, -2.308675192e-06, 4.871582781e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-7")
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
