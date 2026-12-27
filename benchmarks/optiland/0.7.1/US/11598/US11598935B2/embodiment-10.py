"""US11598935B2/embodiment-10: miniature camera lens, 9 elements, 6.95 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.95 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.687, None),  # 1: stop
    (2.798, 0.98, (1.545, 56.1)),
    (38.155, 0.051, None),
    (9.661, 0.325, (1.634, 23.8)),
    (4.186, 0.465, None),  # 5
    (13.008, 0.25, (1.634, 23.8)),
    (9.457, 0.146, None),
    (INF, 0.124, None),
    (-160.829, 0.559, (1.544, 56)),
    (-19.531, -0.232, None),  # 10
    (INF, 0.417, None),
    (-87.174, 0.53, (1.544, 56)),
    (-5.452, 0.04, None),
    (-6.753, 0.36, (1.639, 23.5)),
    (-55.496, 0.582, None),  # 15
    (5.7, 0.467, (1.669, 19.5)),
    (7.981, 0.435, None),
    (42.012, 0.544, (1.583, 30.2)),
    (-6.161, 0.708, None),
    (-5.807, 0.719, (1.583, 30.2)),  # 20
    (4.058, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-0.664, 4.7045e-03, 1.0143e-03, -6.7722e-04, 5.5329e-04, -2.4377e-04, 5.6436e-05, -5.8131e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-98.871, 6.3619e-04, 1.5075e-03, -1.0022e-03, 4.6922e-04, -1.7732e-04, 3.911e-05, -3.9791e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-4.9918, -5.9798e-03, 3.7937e-03, -6.0774e-04, 1.1223e-04, 1.9076e-06, 3.2693e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.6727, -9.1343e-03, 2.8227e-03, -1.0701e-04, 3.0061e-04, -9.1259e-05, 3.13e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.49062, -1.9034e-02, -1.8819e-03, 1.2069e-03, 5.9344e-04, -1.9503e-04, 1.0102e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (14.821, -1.7052e-02, -1.4916e-03, 9.8084e-04, 9.0014e-04, -2.4969e-04, 1.0721e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -7.4775e-03, -1.2034e-03, 1.7483e-04, -9.8039e-04, 1.0844e-03, -4.5207e-04, 9.007e-05, -6.7487e-06, 0.0, 0.0, 0.0),
    10: (59.415, -1.7726e-02, -5.6439e-03, 6.8535e-03, -5.5846e-03, 2.7567e-03, -7.6414e-04, 1.1185e-04, -6.5707e-06, 0.0, 0.0, 0.0),
    12: (-1.0, -1.7212e-02, -1.2738e-02, 8.0921e-03, -3.63e-03, 6.2287e-04, 2.9698e-04, -1.7031e-04, 3.1901e-05, -2.1383e-06, 0.0, 0.0),
    13: (3.8796, 3.3209e-02, -5.5131e-02, 3.7938e-02, -1.5781e-02, 3.8698e-03, -4.546e-04, -2.5758e-06, 6.0046e-06, -4.1743e-07, 0.0, 0.0),
    14: (1.1589, 1.0125e-02, -3.1668e-02, 2.4814e-02, -1.0222e-02, 2.3188e-03, -2.4218e-04, -2.0329e-06, 2.6902e-06, -1.7053e-07, 0.0, 0.0),
    15: (-1.0, -3.1368e-02, 1.0766e-02, -4.5202e-03, 1.6753e-03, -4.7911e-04, 9.05e-05, -9.768e-06, 5.4402e-07, -1.2918e-08, 0.0, 0.0),
    16: (-9.1401, -1.2311e-02, -1.4882e-03, 1.5973e-03, -9.9906e-04, 3.3216e-04, -6.7548e-05, 8.4535e-06, -6.5777e-07, 3.4208e-08, -1.2164e-09, 2.0121e-11),
    17: (-3.9951, -9.0099e-03, -6.2642e-03, 3.6247e-03, -1.4213e-03, 3.6518e-04, -5.9823e-05, 5.9867e-06, -3.3242e-07, 8.0403e-09, -2.1215e-11, 2.1319e-13),
    18: (-1.0, 1.4436e-02, -9.5985e-03, 1.5984e-03, -2.924e-04, 9.6058e-05, -2.0486e-05, 2.3646e-06, -1.5219e-07, 5.4662e-09, -1.0872e-10, 1.226e-12),
    19: (-1.0, 3.5134e-02, -8.4824e-03, -4.5745e-04, 5.6348e-04, -1.1364e-04, 1.1399e-05, -6.1913e-07, 1.5981e-08, -4.313e-11, -5.2559e-12, 4.5775e-14),
    20: (-22.133, -2.1407e-02, 2.1159e-03, -5.7986e-04, 1.8076e-04, -2.6925e-05, 2.1823e-06, -1.0001e-07, 2.2925e-09, -6.0557e-12, -8.0063e-13, 1.1693e-14),
    21: (-1.0, -3.0787e-02, 5.5685e-03, -9.3214e-04, 1.2087e-04, -1.1463e-05, 7.8601e-07, -3.9182e-08, 1.4078e-09, -3.4645e-11, 5.1743e-13, -3.4888e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18, 9: 20}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-10")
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
