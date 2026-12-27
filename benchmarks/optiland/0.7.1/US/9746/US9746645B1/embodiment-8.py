"""US9746645B1/embodiment-8: miniature camera lens, 6 elements, 6.785 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.785 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (10.49087026, 0.454, (1.545, 55.96)),
    (13.59281462, 0.0, None),
    (INF, 0.176, None),
    (20.5319139, 1.181, (1.545, 55.96)),  # 5
    (-4.61686553, 0.1, None),
    (12.11328642, 0.501, (1.642, 22.46)),
    (4.193648186, 0.742, None),
    (12.35855952, 1.2, (1.545, 55.96)),
    (9.582943835, 0.784, None),  # 10
    (-13.55756689, 1.6, (1.545, 55.96)),
    (-1.979145474, 0.1, None),
    (4.705842882, 1.241, (1.584, 29.88)),
    (1.627219798, 1.379, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-88.28012, 3.237687e-03, -9.801711e-03, 5.762744e-03, -2.323918e-03, 5.624199e-04, -7.350847e-05, 4.113587e-06, 1.181645e-09),
    3: (0.0, -2.186999e-02, -3.875537e-03, 3.604661e-03, -1.325276e-03, 3.424241e-04, -5.701191e-05, 4.529291e-06, 0.0),
    5: (0.0, -1.567146e-02, -7.940353e-03, 6.407662e-03, -2.49124e-03, 6.191214e-04, -9.397936e-05, 6.402167e-06, 0.0),
    6: (0.0, 6.959914e-03, -8.20728e-03, 3.737301e-03, -1.12653e-03, 1.95785e-04, -1.839156e-05, 6.999294e-07, 0.0),
    7: (0.0, -5.027136e-03, -9.207729e-04, 7.92938e-04, -3.579275e-04, 7.194741e-05, -6.551883e-06, 2.223407e-07, 0.0),
    8: (-0.2885527, -1.925885e-02, 5.730929e-03, -1.626828e-03, 2.755241e-04, -2.799142e-05, 1.618737e-06, -4.139242e-08, 0.0),
    9: (0.0, -1.360758e-02, 2.548596e-03, -8.160928e-04, 2.064328e-04, -2.989527e-05, 2.217955e-06, -6.502355e-08, 0.0),
    10: (0.0, -1.246432e-02, 2.193888e-03, -5.08253e-04, 7.344567e-05, -7.281263e-06, 3.807608e-07, -7.329969e-09, 0.0),
    11: (-64.51209, -6.628177e-03, 1.218044e-03, -8.837098e-05, -5.680332e-06, 1.588577e-06, -1.751285e-07, 7.033691e-09, 0.0),
    12: (-1.573394, 1.091744e-02, -2.840972e-03, 3.318933e-04, -1.181012e-05, -4.562742e-07, 3.281386e-08, -4.234044e-11, 0.0),
    13: (-36.30342, 4.147275e-03, -1.75671e-03, 2.443338e-04, -2.115011e-05, 1.113133e-06, -3.208345e-08, 3.830741e-10, 0.0),
    14: (-4.274656, -3.110823e-03, 1.042138e-04, -1.766573e-06, -8.025068e-08, 5.111085e-09, -1.093296e-10, 8.021502e-13, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746645B1/embodiment-8")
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
