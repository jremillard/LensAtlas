"""US10571661B2/embodiment-7: miniature camera lens, 8 elements, 4.44 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.44 / 1.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.39, None),  # 1: stop
    (2.363, 0.684, (1.544, 56)),
    (5.0, 0.03, None),
    (3.131, 0.241, (1.669, 19.4)),
    (2.318, 0.241, None),  # 5
    (2.723, 0.518, (1.544, 56)),
    (7.341, 0.043, None),
    (INF, 0.413, None),
    (1069.663, 0.356, (1.666, 19.7)),
    (11.807, 0.141, None),  # 10
    (-5.232, 0.528, (1.539, 55.9)),
    (-1.908, 0.075, None),
    (6.376, 0.414, (1.651, 21.1)),
    (3.777, 0.37, None),
    (1.412, 0.379, (1.513, 55.5)),  # 15
    (1.016, 0.285, None),
    (2.683, 0.311, (1.513, 55.5)),
    (2.326, 0.299, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.364, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.09091, 5.8347e-05, 1.343e-03, -8.4355e-03, 6.1335e-03, -2.9734e-03, 4.28e-04, 0.0, 0.0, 0.0),
    3: (-0.65336, -2.8838e-02, -2.8326e-02, 2.2668e-02, -7.2569e-03, 6.4819e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-26.269, 6.1769e-03, -7.7454e-02, 8.7631e-02, -4.3446e-02, 1.2359e-02, -1.6036e-03, 0.0, 0.0, 0.0),
    5: (-12.506, 6.2863e-03, -3.9205e-02, 4.3006e-02, -1.2675e-02, -8.3353e-04, 1.115e-03, 0.0, 0.0, 0.0),
    6: (-11.243, 2.3863e-02, -5.1754e-02, 3.2473e-02, -1.882e-02, 6.5114e-03, -7.1158e-04, 0.0, 0.0, 0.0),
    7: (3.4703, -2.0332e-02, -9.0551e-03, -1.8762e-02, 1.5119e-02, -4.6293e-03, 3.3959e-04, 0.0, 0.0, 0.0),
    9: (-21.585, -1.0355e-01, 6.0574e-02, -1.2101e-01, 7.7241e-02, 2.6013e-03, -1.7012e-02, 4.1129e-03, 0.0, 0.0),
    10: (53.878, -2.0154e-01, 3.8668e-01, -5.8192e-01, 4.5911e-01, -1.9318e-01, 4.0767e-02, -3.3459e-03, -7.0049e-06, 0.0),
    11: (9.1327, -2.0223e-01, 6.3873e-01, -8.998e-01, 7.1865e-01, -3.3543e-01, 8.9232e-02, -1.2401e-02, 6.9306e-04, 0.0),
    12: (-1.2472, 3.7248e-02, -3.9594e-02, 1.7445e-02, 1.2601e-02, -1.4168e-02, 4.6087e-03, -5.0457e-04, 0.0, 0.0),
    13: (2.8762, 1.3797e-01, -2.5431e-01, 2.1006e-01, -1.1952e-01, 4.5358e-02, -1.1179e-02, 1.6142e-03, -1.0127e-04, 0.0),
    14: (-6.7174, 4.5467e-02, -8.1099e-02, 4.2496e-02, -1.4165e-02, 2.8942e-03, -3.1523e-04, 1.3866e-05, 0.0, 0.0),
    15: (-6.2724, -1.4691e-01, 2.4563e-02, -3.165e-03, 4.4234e-03, -2.176e-03, 4.9708e-04, -6.0641e-05, 3.8323e-06, -9.844e-08),
    16: (-4.0121, -1.3891e-01, 6.7302e-02, -2.29e-02, 4.8428e-03, -5.0171e-04, 3.2094e-07, 5.016e-06, -4.3105e-07, 1.1697e-08),
    17: (-90.0, -1.069e-01, 1.2531e-01, -6.4542e-02, 1.8001e-02, -2.9823e-03, 3.0288e-04, -1.8551e-05, 6.3046e-07, -9.151e-09),
    18: (-65.886, -6.0163e-02, 6.1593e-02, -2.7041e-02, 6.3193e-03, -8.7498e-04, 7.4617e-05, -3.8722e-06, 1.129e-07, -1.4278e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10571661B2/embodiment-7")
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
