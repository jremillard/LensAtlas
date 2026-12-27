"""US11215798B2/embodiment-4: miniature camera lens, 6 elements, 3.92 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.92 / 2.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (2.311, 0.88, (1.545, 56.1)),
    (-4.038, 0.075, None),
    (INF, 0.08, None),
    (-9.763, 0.21, (1.669, 19.5)),  # 5
    (6.703, 0.241, None),
    (7.529, 0.299, (1.566, 37.4)),
    (6.434, 0.344, None),
    (-3.242, 0.426, (1.639, 23.5)),
    (-3.36, 0.03, None),  # 10
    (1.644, 0.408, (1.544, 56)),
    (2.735, 0.383, None),
    (2.553, 0.354, (1.534, 55.9)),
    (1.166, 0.391, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.1119, 4.1487e-02, -2.0522e-02, -1.0654e-01, -7.9307e-02, 6.5815e-01, -9.3527e-01, 4.2794e-01, 0.0, 0.0),
    3: (-40.406, -1.0118e-01, -1.1362e-01, 5.2939e-01, -1.3835e+00, 2.0911e+00, -1.6685e+00, 5.4576e-01, 0.0, 0.0),
    5: (0.0, 1.4874e-01, -1.2064e-01, -9.7104e-02, 5.8813e-01, -9.5925e-01, 8.2919e-01, -3.0143e-01, 0.0, 0.0),
    6: (-99.0, 1.8139e-01, -2.0991e-01, 5.4061e-01, -1.0721e+00, 1.1248e+00, -4.3838e-01, 0.0, 0.0, 0.0),
    7: (21.798, -1.4958e-01, -4.4894e-01, 1.7043e+00, -2.8042e+00, 2.3575e+00, -7.5633e-01, 0.0, 0.0, 0.0),
    8: (5.52, -1.718e-02, -6.2604e-01, 1.1978e+00, -1.1189e+00, 3.6744e-01, 1.6805e-01, -1.0103e-01, 0.0, 0.0),
    9: (-0.99694, 5.0576e-01, -8.5524e-01, 6.7014e-01, -1.2449e-01, -2.6745e-01, 2.0686e-01, -4.4636e-02, 0.0, 0.0),
    10: (-3.4314, 3.4529e-01, -5.882e-01, 4.8305e-01, -1.8245e-01, -2.1749e-02, 4.2202e-02, -1.2093e-02, 1.0253e-03, 0.0),
    11: (-0.71596, -7.5599e-02, -1.6933e-01, 2.397e-01, -2.5163e-01, 1.9058e-01, -9.6326e-02, 2.9914e-02, -5.0507e-03, 3.5062e-04),
    12: (-40.342, 9.5036e-02, -2.0612e-01, 1.7209e-01, -1.0135e-01, 4.3832e-02, -1.2882e-02, 2.3304e-03, -2.2735e-04, 8.9074e-06),
    13: (0.0, -4.0175e-01, 1.229e-01, 3.9322e-02, -4.1111e-02, 1.357e-02, -2.3349e-03, 2.1303e-04, -8.1705e-06, -1.6817e-08),
    14: (-1.1343, -4.5704e-01, 3.2696e-01, -1.7614e-01, 6.9443e-02, -1.9153e-02, 3.5134e-03, -4.035e-04, 2.6085e-05, -7.2132e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11215798B2/embodiment-4")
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
