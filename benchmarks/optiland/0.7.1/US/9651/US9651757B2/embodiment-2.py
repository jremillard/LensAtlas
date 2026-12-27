"""US9651757B2/embodiment-2: miniature camera lens, 5 elements, 3.736 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.736 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.29314, None),  # 1: stop
    (1.55019, 0.485702, (1.5441, 56.1)),
    (5.57808, 0.573897, None),
    (-4.51338, 0.431526, (1.5441, 56.1)),
    (-1.72725, 0.104831, None),  # 5
    (-1.02096, 0.23, (1.6425, 22.465)),
    (-2.06286, 0.393512, None),
    (3.40929, 0.606578, (1.6142, 25.59)),
    (-2.88795, 0.385878, None),
    (-2.18563, 0.201715, (1.5441, 56.1)),  # 10
    (3.34847, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.594835, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.014137, 3.50872e-03, 3.73889e-03, -4.63034e-03, 3.10388e-03, -4.70632e-02, 8.8925e-02, -6.77938e-02, 2.52211e-03),
    3: (-9.617622, 5.26325e-03, -9.55385e-03, -2.6621e-02, -8.42124e-03, 1.32845e-01, -3.9188e-01, 4.02388e-01, -1.56641e-01),
    4: (-6.992485, -1.02501e-01, -2.18613e-02, -9.76049e-02, 1.97474e-02, 6.53677e-02, -4.33721e-02, -1.41837e-01, 1.11366e-01),
    5: (-3.9719, -9.08359e-02, 7.98399e-02, -1.29003e-01, -4.53549e-02, -8.17092e-03, 3.50727e-02, 2.04185e-02, -1.71945e-02),
    6: (-2.261144, 2.14378e-02, 7.05677e-02, -1.02874e-01, -1.35856e-03, -2.88475e-02, 1.63909e-02, 4.8713e-02, -4.566e-02),
    7: (-1.066389, 3.03418e-02, 6.17927e-03, 8.46591e-03, 1.38731e-02, 2.17513e-03, -5.76279e-03, -6.16033e-03, 4.34621e-03),
    8: (-15.633165, -3.36733e-02, -2.4662e-03, -1.24603e-04, -1.0177e-05, -3.52464e-05, -2.72652e-06, 1.62638e-06, 5.46949e-08),
    9: (-23.312562, -1.37877e-03, -6.62558e-04, -3.78081e-04, -6.46074e-05, -7.8848e-06, -3.67304e-06, -7.08326e-07, 6.90943e-08),
    10: (-0.140216, 2.55377e-04, 5.33694e-03, 1.88047e-03, -7.89433e-05, -1.95736e-04, -1.17001e-05, 6.2677e-06, 5.64306e-07),
    11: (-49.59024, -2.40682e-02, 5.23907e-04, 8.11577e-05, -5.4566e-05, -5.51843e-06, 4.55719e-08, 1.22706e-07, -2.48651e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651757B2/embodiment-2")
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
