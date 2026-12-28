"""US12353056B2/table-13: miniature camera lens, 7 elements, 4.59 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.59 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.9417, 0.6812, (1.544, 56)),  # 1: stop
    (5.5087, 0.1142, None),
    (8.3764, 0.22, (1.68, 18.2)),
    (4.9377, 0.1601, None),
    (10.3676, 0.3277, (1.535, 55.7)),  # 5
    (-33.5769, 0.324, None),
    (-11.406, 0.2205, (1.671, 19.2)),
    (301.9938, 0.2609, None),
    (4.7488, 0.2252, (1.614, 25.9)),
    (4.7116, 0.3738, None),  # 10
    (6.2278, 0.409, (1.567, 37.4)),
    (-5.2227, 0.7685, None),
    (15.813, 0.5178, (1.535, 55.7)),
    (1.6836, 0.2, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.5847, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.888, 2.499e-02, 8.615e-03, 6.501e-02, -7.349e-01, 3.122e+00, -7.787e+00, 1.271e+01, -1.42e+01, 1.108e+01, -6.027e+00, 2.242e+00, -5.439e-01, 7.748e-02, -4.917e-03),
    2: (-36.395, -3.328e-02, 2.669e-01, -1.794e+00, 7.536e+00, -2.141e+01, 4.295e+01, -6.234e+01, 6.619e+01, -5.136e+01, 2.877e+01, -1.13e+01, 2.952e+00, -4.597e-01, 3.227e-02),
    3: (17.687, -6.526e-02, 2.644e-01, -1.591e+00, 6.546e+00, -1.444e+01, 7.779e+00, 4.708e+01, -1.534e+02, 2.435e+02, -2.399e+02, 1.53e+02, -6.169e+01, 1.434e+01, -1.468e+00),
    4: (13.687, 2.625e-03, -7.099e-01, 8.934e+00, -6.88e+01, 3.619e+02, -1.346e+03, 3.602e+03, -7.001e+03, 9.873e+03, -9.985e+03, 7.05e+03, -3.297e+03, 9.171e+02, -1.148e+02),
    5: (-1.914, -1.011e-02, 8.314e-02, -2.299e+00, 2.517e+01, -1.588e+02, 6.532e+02, -1.852e+03, 3.722e+03, -5.348e+03, 5.462e+03, -3.873e+03, 1.811e+03, -5.022e+02, 6.251e+01),
    6: (-26.283, -1.504e-02, -2.035e-01, 3.004e+00, -2.403e+01, 1.211e+02, -4.15e+02, 1.005e+03, -1.754e+03, 2.211e+03, -1.996e+03, 1.256e+03, -5.235e+02, 1.297e+02, -1.445e+01),
    7: (33.497, -1.19e-01, 2.047e-01, -1.216e+00, 6.513e+00, -2.966e+01, 1.029e+02, -2.615e+02, 4.8e+02, -6.311e+02, 5.867e+02, -3.756e+02, 1.573e+02, -3.879e+01, 4.264e+00),
    8: (-99.0, -1.354e-01, 1.801e-01, -5.121e-01, 2.008e+00, -7.992e+00, 2.304e+01, -4.59e+01, 6.397e+01, -6.295e+01, 4.36e+01, -2.08e+01, 6.51e+00, -1.204e+00, 9.983e-02),
    9: (-29.677, -2.246e-01, 5.019e-01, -2.23e+00, 8.547e+00, -2.261e+01, 4.14e+01, -5.388e+01, 5.058e+01, -3.432e+01, 1.666e+01, -5.629e+00, 1.256e+00, -1.66e-01, 9.823e-03),
    10: (0.845, -2.494e-01, 2.262e-01, -5.205e-01, 1.553e+00, -3.421e+00, 5.18e+00, -5.533e+00, 4.252e+00, -2.361e+00, 9.367e-01, -2.579e-01, 4.667e-02, -4.975e-03, 2.364e-04),
    11: (5.354, -1.941e-03, -5.77e-02, 1.113e-01, -1.56e-01, 1.72e-01, -1.593e-01, 1.116e-01, -5.516e-02, 1.886e-02, -4.414e-03, 6.933e-04, -6.983e-05, 4.077e-06, -1.05e-07),
    12: (-6.321, 4.04e-02, 3.056e-02, -1.217e-01, 2.422e-01, -2.869e-01, 2.119e-01, -1.041e-01, 3.537e-02, -8.478e-03, 1.431e-03, -1.668e-04, 1.278e-05, -5.792e-07, 1.177e-08),
    13: (-2.563, -1.961e-01, 8.78e-02, -1.508e-02, -3.392e-03, 2.797e-03, -8.394e-04, 1.546e-04, -1.935e-05, 1.703e-06, -1.056e-07, 4.537e-09, -1.285e-10, 2.163e-12, -1.638e-14),
    14: (-5.104, -1.167e-01, 6.683e-02, -2.723e-02, 7.987e-03, -1.691e-03, 2.561e-04, -2.758e-05, 2.093e-06, -1.099e-07, 3.858e-09, -8.494e-11, 1.049e-12, -6.267e-15, 2.544e-17),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12353056B2/table-13")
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
