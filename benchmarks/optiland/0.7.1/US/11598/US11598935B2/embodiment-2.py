"""US11598935B2/embodiment-2: miniature camera lens, 9 elements, 3.59 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.59 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.986, 0.4, (1.515, 56.6)),  # 1: stop
    (3.998, 1.515, None),
    (2.27, 0.933, (1.583, 30.2)),
    (3.151, 0.573, None),
    (6.943, 0.407, (1.544, 56)),  # 5
    (42.638, 0.059, None),
    (-450.357, 0.251, (1.686, 18.4)),
    (17.766, 0.032, None),
    (15.834, 1.003, (1.544, 56)),
    (-3.257, 0.588, None),  # 10
    (12.578, 0.514, (1.544, 56)),
    (-13.477, 0.305, None),
    (-2.795, 0.287, (1.686, 18.4)),
    (-6.469, 0.45, None),
    (3.838, 0.85, (1.544, 56)),  # 15
    (-5.728, 0.373, None),
    (2.604, 0.424, (1.515, 56.6)),
    (1.196, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.328, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-98.363, 3.5461e-03, 5.6951e-05, -4.6957e-05, 7.0465e-06, -5.9483e-07, 3.1605e-08, -1.0495e-09, 2.0034e-11, -1.6937e-13, 0.0, 0.0),
    2: (-0.27766, 2.1556e-03, -1.3287e-03, 9.12e-04, -3.248e-04, 7.364e-05, -1.0803e-05, 1.0126e-06, -5.4948e-08, 1.2832e-09, 0.0, 0.0),
    3: (-0.078274, 6.0809e-04, -2.7839e-03, 1.0196e-02, -1.0923e-02, 7.4838e-03, -3.1024e-03, 7.4787e-04, -8.8441e-05, 3.0441e-06, 0.0, 0.0),
    4: (2.9188, 2.6127e-02, -5.2469e-03, 4.0573e-02, -6.2517e-02, 6.1552e-02, -3.2455e-02, 8.9817e-03, -8.7925e-04, 0.0, 0.0, 0.0),
    5: (-1.8529, 2.7549e-03, 8.1475e-03, -4.3517e-02, 1.1027e-01, -1.758e-01, 1.7712e-01, -1.1283e-01, 4.1962e-02, -7.0395e-03, 0.0, 0.0),
    6: (-1.0, -2.7793e-03, -3.9311e-02, 1.0365e-01, -1.9734e-01, 2.733e-01, -2.6105e-01, 1.5394e-01, -4.8916e-02, 6.2113e-03, 0.0, 0.0),
    7: (-1.0, -6.4248e-03, -4.1714e-02, 1.1733e-01, -1.9731e-01, 2.4584e-01, -2.1967e-01, 1.2513e-01, -3.9183e-02, 5.0334e-03, 0.0, 0.0),
    8: (-7.6689, 1.033e-02, -5.5691e-02, 1.177e-01, -1.2988e-01, 8.4994e-02, -3.2691e-02, 6.4783e-03, -3.3822e-04, -5.0989e-05, 0.0, 0.0),
    9: (28.755, 1.3102e-02, -5.1853e-02, 9.5623e-02, -1.0045e-01, 6.3064e-02, -2.2594e-02, 3.9239e-03, -1.0207e-04, -3.9335e-05, 0.0, 0.0),
    10: (-9.2998, -5.9928e-02, 1.6078e-02, -1.5019e-02, 1.2933e-02, -1.0147e-02, 6.3148e-03, -2.6459e-03, 6.3801e-04, -6.3584e-05, 0.0, 0.0),
    11: (-36.213, -3.3475e-02, 4.4259e-03, -6.4679e-04, -2.7616e-03, 6.8407e-04, 7.2188e-04, -4.9528e-04, 1.1837e-04, -1.0103e-05, 0.0, 0.0),
    12: (-3.0279, -1.3629e-02, -3.6403e-02, 4.9848e-02, -3.6322e-02, 1.5556e-02, -4.1998e-03, 7.0961e-04, -6.8021e-05, 2.7874e-06, 0.0, 0.0),
    13: (-3.1922, -6.9276e-03, -5.4804e-02, 7.752e-02, -4.7998e-02, 1.6581e-02, -3.4759e-03, 4.4387e-04, -3.1387e-05, 8.4779e-07, 0.0, 0.0),
    14: (1.266, -1.4134e-02, -2.2095e-02, 3.1054e-02, -1.5719e-02, 4.3471e-03, -7.185e-04, 7.1146e-05, -3.915e-06, 9.2525e-08, 0.0, 0.0),
    15: (-3.16, 4.1998e-02, -2.0329e-02, 3.8964e-03, -3.3145e-04, -2.4977e-06, 2.8171e-06, -2.2509e-07, 7.6212e-09, -9.8139e-11, 0.0, 0.0),
    16: (-49.947, 1.4197e-01, -6.0244e-02, 1.4435e-02, -2.214e-03, 2.2241e-04, -1.4495e-05, 5.867e-07, -1.3328e-08, 1.2933e-10, 0.0, 0.0),
    17: (-1.2217, -8.1731e-03, -3.4202e-02, 1.7927e-02, -4.5662e-03, 6.9794e-04, -6.8598e-05, 4.4422e-06, -1.8853e-07, 5.0454e-09, -7.7199e-11, 5.1459e-13),
    18: (-2.9779, -2.604e-02, -5.6518e-03, 3.6753e-03, -7.0471e-04, 6.4533e-05, -2.5161e-06, -3.7525e-08, 8.053e-09, -3.4037e-10, 6.5156e-12, -4.8968e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-2")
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
