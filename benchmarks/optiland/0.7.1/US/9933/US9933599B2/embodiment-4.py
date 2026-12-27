"""US9933599B2/embodiment-4: miniature camera lens, 5 elements, 3.302 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.302 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.161867, None),  # 1: stop
    (1.80786, 0.52999, (1.565, 58)),
    (7.15281, 0.41146, None),
    (352.7484, 0.232991, (1.65, 21.4)),
    (55.26001, 0.258446, None),  # 5
    (-0.87521, 0.2, (1.65, 21.4)),
    (-0.82497, 0.05, None),
    (-3.829, 0.84826, (1.565, 58)),
    (-0.95714, 0.201017, None),
    (58.67035, 0.204213, (1.607, 26.6)),  # 10
    (1.0379, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.813624, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.281593, -2.79991e-02, 2.58265e-02, -1.21427e-01, 7.19618e-02, 2.98613e-02, -8.59443e-02),
    3: (13.531242, -5.63955e-02, -1.01766e-01, 5.23808e-02, -3.86362e-02, -1.10876e-01, 9.45287e-02),
    4: (50.0, -1.78047e-01, -1.74148e-01, -1.17752e-01, 1.52523e-01, 3.1991e-02, -4.8071e-03),
    5: (50.0, -5.80677e-02, -2.05319e-01, 6.03216e-02, -6.6341e-03, -7.88853e-02, 6.85303e-02),
    6: (-2.421851, -5.95658e-02, 2.51302e-01, -7.96404e-02, -1.02609e-01, -1.03601e-02, 5.4891e-02),
    7: (-2.431151, -1.77838e-02, 1.07957e-01, 9.14892e-02, -4.24449e-02, -6.38369e-02, 4.11383e-02),
    8: (-1.323876, 9.79154e-02, -1.05483e-02, -2.23733e-02, 2.70102e-03, 5.53148e-03, -1.41786e-03),
    9: (-3.750761, -2.43981e-02, -2.5222e-03, 2.3209e-02, -4.67818e-03, -3.89556e-03, 1.20332e-03),
    10: (-50.0, -3.9311e-02, -4.62775e-02, 1.39746e-02, 1.82907e-03, -5.28503e-04, -2.82404e-04),
    11: (-6.354715, -8.00998e-02, 1.07123e-02, -8.23911e-04, 6.24709e-06, -9.15167e-06, -5.64816e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9933599B2/embodiment-4")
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
