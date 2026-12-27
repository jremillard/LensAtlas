"""US10036873B2/embodiment-4: wide-angle lens, 6 elements, 3.24 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.24 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.71, 0.451, (1.544, 55.9)),  # 1
    (-3.145, 0.03, None),
    (2.024, 0.25, (1.666, 20.3)),
    (1.426, 0.181, None),
    (INF, 0.146, None),  # 5: stop
    (27.33, 0.475, (1.544, 55.9)),
    (-2.26, 0.04, None),
    (4.944, 0.3, (1.666, 20.3)),
    (3.241, 0.664, None),
    (-1.68, 0.606, (1.544, 55.9)),  # 10
    (-0.685, 0.119, None),
    (3.968, 0.35, (1.552, 49)),
    (0.727, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.377, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-99.0, 2.295e-02, -1.3738e-02, 8.128e-03, -3.4922e-03, 6.6949e-04, 0.0, 0.0),
    2: (-38.95, 2.954e-02, -3.3682e-02, 2.4616e-02, -1.0135e-02, 1.9634e-03, 0.0, 0.0),
    3: (-8.8674, -4.8049e-02, -2.3685e-02, -1.7319e-01, 2.4791e-01, -8.7405e-02, 0.0, 0.0),
    4: (-5.6547, -1.5726e-01, 1.593e-01, -4.3446e-01, 4.5538e-01, -5.6403e-02, 0.0, 0.0),
    6: (-19.251, -1.1437e-02, -1.1335e-01, 4.1491e-02, -3.1401e-01, 5.8293e-01, -2.3905e-01, 0.0),
    7: (-0.1385, -1.6409e-01, 2.3158e-01, -3.5967e-01, -2.7351e-02, 5.0972e-01, -3.2962e-01, 0.0),
    8: (-2.6269, -2.3629e-01, 3.3386e-01, -6.0069e-01, 6.8084e-01, -3.1733e-01, 2.6698e-02, 0.0),
    9: (-72.683, 1.1807e-01, -5.0217e-01, 1.0383e+00, -1.442e+00, 1.2482e+00, -5.9008e-01, 1.158e-01),
    10: (-1.1707, -1.6281e-01, 5.4843e-01, -1.5123e+00, 2.2544e+00, -1.839e+00, 7.7816e-01, -1.3144e-01),
    11: (-3.9434, -3.4277e-01, 5.546e-01, -7.7418e-01, 6.4144e-01, -2.757e-01, 5.9387e-02, -5.2183e-03),
    12: (-25.396, -3.6444e-02, -6.5568e-02, 6.1009e-02, -2.5103e-02, 5.4661e-03, -6.0079e-04, 2.6141e-05),
    13: (-5.4117, -6.5469e-02, 1.7098e-02, -2.7935e-03, 4.6535e-05, 5.6162e-05, -9.4386e-06, 5.2526e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10036873B2/embodiment-4")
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
