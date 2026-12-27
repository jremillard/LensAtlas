"""US11442256B2/embodiment-3: miniature camera lens, 6 elements, 5.72 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.72 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.357, None),  # 1: stop
    (1.542, 0.952, (1.545, 55.9)),
    (-7.175, 0.115, None),
    (-6.18, 0.22, (1.666, 20.4)),
    (5.883, 0.232, None),  # 5
    (-17.978, 0.311, (1.656, 21.5)),
    (11.665, 0.063, None),
    (INF, 0.181, None),
    (9.995, 0.252, (1.675, 19.4)),
    (-16.18, 0.036, None),  # 10
    (-5.727, 0.22, (1.545, 55.9)),
    (-44.139, 0.088, None),
    (INF, 1.149, None),
    (-2.182, 0.687, (1.545, 55.9)),
    (-8.212, 0.3, None),  # 15
    (INF, 0.21, (1.518, 64.2)),
    (INF, 0.276, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12538, -2.1053e-03, 6.9006e-03, -1.3978e-02, 1.1103e-02, -4.6839e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-6.0222, 9.1437e-02, -1.6146e-01, 1.5967e-01, -8.8405e-02, 2.4811e-02, -2.5908e-03, 0.0, 0.0, 0.0),
    4: (13.815, 2.1214e-01, -3.5046e-01, 4.0307e-01, -2.8182e-01, 1.193e-01, -2.2572e-02, 0.0, 0.0, 0.0),
    5: (14.103, 1.739e-01, -1.0997e-01, 3.343e-01, -3.0218e-01, 1.3635e-01, -4.8021e-02, 0.0, 0.0, 0.0),
    6: (90.0, 2.7955e-02, 4.4332e-01, -4.5727e-01, 4.6744e-01, -4.1271e-01, 1.8392e-01, 0.0, 0.0, 0.0),
    7: (42.513, -1.3225e-01, 3.9891e-01, -3.5257e-01, 1.4129e-01, -1.0805e-01, 0.0, 0.0, 0.0, 0.0),
    9: (89.138, -2.9362e-01, 6.2567e-02, -1.0642e+00, 2.6566e+00, -3.6417e+00, 2.066e+00, 0.0, 0.0, 0.0),
    10: (67.617, -6.1233e-01, 3.1859e+00, -1.3015e+01, 2.9099e+01, -3.6456e+01, 2.4153e+01, -6.4893e+00, 0.0, 0.0),
    11: (-43.691, -7.7297e-01, 4.8873e+00, -1.7538e+01, 3.7205e+01, -4.5671e+01, 3.0011e+01, -8.228e+00, 0.0, 0.0),
    12: (90.0, -1.3416e-01, 8.6108e-01, -2.0457e+00, 3.2192e+00, -3.4268e+00, 2.294e+00, -8.6486e-01, 1.3943e-01, 0.0),
    14: (-0.22857, -1.647e-01, 2.6122e-01, -3.2727e-01, 2.8577e-01, -1.6068e-01, 5.5944e-02, -1.12e-02, 1.1038e-03, -3.4925e-05),
    15: (-1.0, -2.1573e-01, 2.5412e-01, -2.5526e-01, 1.8412e-01, -9.3446e-02, 3.228e-02, -7.2156e-03, 9.3858e-04, -5.4047e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11442256B2/embodiment-3")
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
