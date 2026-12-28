"""US11828910B2/embodiment-2: miniature camera lens, 5 elements, 2.94 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.613, 0.426, (1.545, 56.1)),
    (6.03, 0.141, None),
    (INF, 0.246, None),
    (18.701, 0.2, (1.705, 14)),  # 5
    (5.977, 0.192, None),
    (5.237, 0.326, (1.584, 28.2)),
    (2.486, 0.223, None),
    (2.717, 0.674, (1.534, 55.9)),
    (-0.942, 0.086, None),  # 10
    (3.25, 0.355, (1.545, 56.1)),
    (0.641, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-7.4957, 1.804e-01, -1.0445e-01, -5.0485e-01, 1.5263e+00, -2.135e+00, 1.0192e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -6.1839e-02, -2.6044e-01, 7.7693e-01, -2.1283e+00, 2.5574e+00, -1.1188e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.0575e-01, -4.2122e-01, 1.4453e+00, -3.5019e+00, 4.4947e+00, -1.9772e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (30.952, -8.9962e-02, -2.1885e-01, 7.2363e-01, -1.2869e+00, 1.3041e+00, -4.5531e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.98901, -4.5746e-01, 1.3237e+00, -4.2163e+00, 9.0963e+00, -1.2292e+01, 1.0083e+01, -4.5416e+00, 8.5052e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-3.9031, -6.7137e-01, 1.5981e+00, -3.5593e+00, 4.9517e+00, -4.1211e+00, 1.7411e+00, -6.6411e-03, -2.759e-01, 7.0291e-02, 0.0, 0.0, 0.0),
    9: (-4.3765, -2.3525e-01, 4.3653e-01, -1.0601e-01, -8.9392e-01, 1.832e+00, -1.9288e+00, 1.2431e+00, -5.0134e-01, 1.2316e-01, -1.6854e-02, 9.8546e-04, 0.0),
    10: (-0.92939, 3.9308e-01, -6.6978e-01, 1.5323e+00, -1.8012e+00, 1.1757e+00, -4.6249e-01, 1.1286e-01, -1.6782e-02, 1.3981e-03, -5.0315e-05, 0.0, 0.0),
    11: (0.058583, -8.0521e-01, 1.2441e+00, -1.329e+00, 9.1955e-01, -3.9333e-01, 9.5113e-02, -6.6889e-03, -3.3453e-03, 1.2296e-03, -1.9716e-04, 1.6403e-05, -5.7635e-07),
    12: (-3.8803, -3.9905e-01, 6.4482e-01, -7.6235e-01, 6.3372e-01, -3.7258e-01, 1.5557e-01, -4.6057e-02, 9.5702e-03, -1.3621e-03, 1.2631e-04, -6.8695e-06, 1.6611e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11828910B2/embodiment-2")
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
