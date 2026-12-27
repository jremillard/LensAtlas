"""US12717117B2/embodiment-1: miniature camera lens, 6 elements, 3.26 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.26 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.3333, 0.2, (1.545, 56.1)),  # 1
    (1.5961, 0.782, None),
    (INF, 0.089, None),  # 3: stop
    (111.6549, 0.508, (1.534, 55.9)),
    (-2.0307, 0.1, None),  # 5
    (INF, 4.2, (1.829, 34.9)),
    (INF, 0.5, None),
    (6.1271, 0.22, (1.686, 18.4)),
    (2.4433, 0.085, None),
    (3.8026, 1.63, (1.544, 56)),  # 10
    (-5.8928, 0.1, None),
    (INF, 0.992, None),
    (5.1119, 1.74, (1.544, 56)),
    (-3.2476, 0.16, None),
    (1.6125, 0.43, (1.686, 18.4)),  # 15
    (1.0339, 0.957, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.154, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-30.8916, 2.8888215e-02, -7.6055978e-02, 2.4831432e-02, 3.4675841e-02, -5.1473829e-02, 2.7060015e-02, -5.1791716e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-4.17687, 1.7521274e-01, -6.3268869e-02, -2.5353143e-01, 7.3727805e-01, -9.3789552e-01, 5.9258094e-01, -1.4563788e-01, 0.0, 0.0, 0.0, 0.0),
    4: (-0.000000003, 1.8432775e-02, -6.0825284e-02, 3.16157e-01, -9.5193264e-01, 1.6461067e+00, -1.6269729e+00, 8.5038304e-01, -1.8219217e-01, 0.0, 0.0, 0.0),
    5: (-0.286568, -6.927458e-03, -1.0484617e-02, 3.2731199e-02, -8.4255791e-02, 9.8269293e-02, -5.3933931e-02, 1.0193941e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -3.5689437e-02, 4.5556723e-02, -1.9597207e-02, -9.325286e-03, 1.728761e-02, -1.1290649e-02, 4.386098e-03, -1.086508e-03, 1.68238e-04, -1.4846622e-05, 5.6976026e-07),
    9: (-8.8143, -4.0575567e-02, 5.9574699e-02, -4.382574e-02, 2.1495131e-02, -7.6419026e-03, 1.9768804e-03, -3.5912668e-04, 4.2965167e-05, -3.0209908e-06, 9.4104638e-08, 0.0),
    10: (-12.6633, 2.4299197e-02, -3.3241909e-02, 2.5913032e-02, -1.2446136e-02, 4.1420307e-03, -9.9845953e-04, 1.712996e-04, -1.9591461e-05, 1.3237226e-06, -3.9695655e-08, 0.0),
    11: (1.63424, 3.6611443e-02, -3.164487e-02, 9.8392224e-03, -4.5608043e-04, -7.5398157e-04, 3.0665784e-04, -5.8048527e-05, 5.5803428e-06, -2.1639684e-07, 0.0, 0.0),
    13: (-39.7198, 8.2646976e-02, -4.6391842e-02, 1.8762565e-02, -6.0506708e-03, 1.3770157e-03, -2.020512e-04, 1.8074887e-05, -8.9854381e-07, 1.9055426e-08, 0.0, 0.0),
    14: (-3.99133, 6.2900325e-02, -2.3784716e-02, 1.2651265e-03, 1.5206918e-03, -6.1488488e-04, 1.3409785e-04, -1.8486825e-05, 1.558495e-06, -7.2328088e-08, 1.4060425e-09, 0.0),
    15: (-1.79805, -5.6190602e-02, -6.6641189e-03, -1.0731058e-02, 1.0858548e-02, -3.8862549e-03, 7.602016e-04, -8.9827069e-05, 6.4319516e-06, -2.5783913e-07, 4.4463263e-09, 0.0),
    16: (-1.62115, -6.127672e-02, -2.4529522e-02, 1.694938e-02, -4.1857323e-03, 5.6353063e-04, -4.4132811e-05, 1.8963953e-06, -3.4552925e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12717117B2/embodiment-1")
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
