"""US9857561B2/table-19: miniature camera lens, 7 elements, 3.095 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.095 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.34145042, 2.097, (1.565, 58)),  # 1
    (10.11152851, 7.237, None),
    (-56.50144643, 2.316, (1.55, 56.5)),
    (6.720156187, 3.519, None),
    (35.59023497, 18.535, (1.607, 26.6)),  # 5
    (-11.30864784, -0.492, None),
    (INF, 1.189, None),  # 7: stop
    (8.872347017, 3.515, (1.565, 58)),
    (-9.909725751, 0.425, None),
    (-11.84891075, 1.001, (1.65, 21.4)),  # 10
    (6.670198596, 0.665, None),
    (23.4074192, 0.951, (1.565, 58)),
    (-20.65552271, 0.05, None),
    (8.005255119, 4.29, (1.565, 58)),
    (30.66699945, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 3.402, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.787389, 2.960526e-06, 4.261283e-09, 6.069002e-12, 1.206308e-14, 1.996744e-17, -6.667679e-21),
    2: (-0.1689557, -8.799832e-05, -2.201764e-07, -4.538784e-09, 1.352362e-11, 9.479451e-14, -1.845217e-15),
    3: (-1.709276, -2.723596e-07, 1.735386e-08, 2.321919e-10, -2.203174e-12, 3.284499e-14, -8.098869e-17),
    4: (-0.07552931, 2.127933e-04, 1.347791e-06, -2.467755e-08, -3.878849e-09, -2.304288e-11, 8.292979e-24),
    5: (-22.30478, -1.754693e-05, 2.259188e-08, -2.903525e-08, -7.519652e-10, 4.679407e-12, 5.305541e-24),
    6: (-3.270154, 1.363137e-04, 5.209906e-06, -1.696252e-07, 1.295874e-08, 5.833845e-21, 7.57605e-24),
    8: (-0.3136533, -7.522593e-05, 4.560659e-06, -1.481943e-07, -4.125191e-09, 4.770072e-21, 7.549254e-24),
    9: (0.7777656, -6.731014e-05, 3.448153e-06, 1.317847e-07, -2.566216e-09, 4.796992e-21, 7.515639e-24),
    10: (0.5936288, -2.940408e-05, -3.853373e-06, 1.77139e-07, 8.738016e-09, 5.593106e-21, 7.560422e-24),
    11: (-2.891721, -2.723246e-04, 1.383034e-05, -2.112574e-07, -8.170637e-09, 5.560064e-22, 7.220138e-24),
    12: (10.02516, 1.247788e-04, 2.48255e-06, 4.076516e-07, -8.620265e-09, 4.356344e-21, 7.495559e-24),
    13: (-34.07747, 2.994303e-04, 1.662326e-05, 1.178597e-07, 1.112336e-08, 5.799994e-21, 7.578122e-24),
    14: (-0.2601878, -8.09206e-05, 4.624377e-06, 3.101844e-07, -1.060868e-08, -1.972253e-21, 7.424777e-24),
    15: (36.62682, 4.464482e-04, 1.939526e-05, 8.008113e-07, 9.98662e-09, 5.16387e-21, 7.549529e-24),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857561B2/table-19")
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
