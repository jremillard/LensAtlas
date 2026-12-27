"""US11314050B2/embodiment-2: miniature camera lens, 8 elements, 7.51 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.51 / 1.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.742, None),  # 1: stop
    (5.317, 1.181, (1.545, 56.1)),
    (-260.138, 0.015, None),
    (4.142, 0.386, (1.701, 14.8)),
    (3.076, 0.671, None),  # 5
    (INF, -0.181, None),
    (7.553, 0.547, (1.679, 18.4)),
    (7.935, 0.217, None),
    (INF, 0.283, None),
    (9.151, 0.452, (1.701, 14.8)),  # 10
    (9.305, 0.192, None),
    (-224.8, 1.854, (1.529, 58.1)),
    (-4.428, 0.198, None),
    (-2.477, 0.487, (1.639, 23.3)),
    (-4.756, 0.015, None),  # 15
    (2.762, 0.92, (1.582, 30.2)),
    (5.862, 1.103, None),
    (6.115, 0.742, (1.562, 44.6)),
    (2.681, 1.16, None),
    (INF, 0.145, (1.517, 64.2)),  # 20
    (INF, 0.393, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.42387, 1.1046e-03, -5.4784e-05, 1.3739e-05, 4.6754e-06, -1.976e-06, 3.3785e-07, -1.8923e-08, 0.0, 0.0),
    3: (0.00000036069, 1.0617e-02, -7.0047e-03, 2.8654e-03, -7.3218e-04, 1.1635e-04, -1.0365e-05, 3.8899e-07, 0.0, 0.0),
    4: (-0.065312, -7.2459e-03, -1.324e-03, -5.2433e-04, 3.3685e-04, -7.1903e-05, 6.6162e-06, -2.1207e-07, 0.0, 0.0),
    5: (-0.00012296, -2.0747e-02, 5.7793e-03, -4.2536e-03, 1.4547e-03, -2.9874e-04, 3.4337e-05, -1.6365e-06, 0.0, 0.0),
    7: (-14.59, -4.8566e-03, 2.3956e-03, -8.2257e-04, -2.854e-05, 3.8202e-05, -3.0007e-06, 0.0, 0.0, 0.0),
    8: (-11.188, -1.0705e-02, 9.864e-04, 1.0677e-03, -9.827e-04, 3.2282e-04, -4.6687e-05, 2.5835e-06, 0.0, 0.0),
    10: (11.643, -1.8441e-02, -4.844e-03, 4.435e-03, -2.2525e-03, 5.9516e-04, -7.7784e-05, 3.851e-06, 0.0, 0.0),
    11: (0.32859, -1.0217e-02, -7.6415e-03, 6.1277e-03, -2.692e-03, 7.0304e-04, -1.058e-04, 8.3919e-06, -2.7056e-07, 0.0),
    12: (90.0, -2.1875e-03, -4.3883e-03, 1.9688e-03, -2.7812e-04, -1.0019e-04, 5.0803e-05, -9.4496e-06, 8.4941e-07, -3.0361e-08),
    13: (-0.54352, -1.4989e-02, -5.1236e-03, 6.0111e-03, -2.4399e-03, 5.8136e-04, -8.9818e-05, 8.8948e-06, -5.1421e-07, 1.3215e-08),
    14: (-0.96866, 2.7318e-02, -1.4206e-02, 6.3816e-03, -1.7331e-03, 2.9189e-04, -2.9978e-05, 1.7909e-06, -5.5567e-08, 6.47e-10),
    15: (-0.67041, 3.7977e-03, -4.3452e-03, 1.7038e-03, -3.2716e-04, 3.3374e-05, -1.0505e-06, -9.7746e-08, 9.1429e-09, -2.1629e-10),
    16: (-1.0382, -1.2092e-02, -7.8531e-04, -2.4697e-04, 1.4113e-04, -2.7389e-05, 2.7069e-06, -1.4235e-07, 3.7582e-09, -3.8709e-11),
    17: (-0.94254, 3.0652e-02, -1.4098e-02, 2.8759e-03, -3.7594e-04, 3.2208e-05, -1.7693e-06, 5.9719e-08, -1.1266e-09, 9.0964e-12),
    18: (-2.6935, -3.4492e-02, 2.0654e-03, 1.7082e-04, -2.924e-05, 1.7337e-06, -5.3907e-08, 8.821e-10, -6.1047e-12, 2.2779e-15),
    19: (-0.91653, -4.4028e-02, 6.0916e-03, -7.045e-04, 6.3487e-05, -3.9713e-06, 1.6049e-07, -3.9595e-09, 5.4063e-11, -3.1273e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11314050B2/embodiment-2")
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
