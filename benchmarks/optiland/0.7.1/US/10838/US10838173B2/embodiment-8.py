"""US10838173B2/embodiment-8: miniature camera lens, 7 elements, 4.21 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.367, None),  # 1: stop
    (2.162, 0.576, (1.545, 56.1)),
    (13.329, 0.03, None),
    (2.268, 0.22, (1.669, 19.5)),
    (1.641, 0.401, None),  # 5
    (INF, 0.082, None),
    (6.327, 0.27, (1.544, 56)),
    (4.34, 0.125, None),
    (6.751, 0.766, (1.544, 56)),
    (-4.18, 0.171, None),  # 10
    (-1.301, 0.312, (1.639, 23.5)),
    (-1.934, 0.08, None),
    (1.408, 0.37, (1.544, 56)),
    (2.061, 0.715, None),
    (2.431, 0.397, (1.534, 55.9)),  # 15
    (1.356, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.318, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.55936, -1.4869e-03, -1.0819e-02, 1.6604e-02, -2.4547e-02, 1.6101e-02, -4.7871e-03, 0.0, 0.0, 0.0),
    3: (-3.6496, -1.5594e-02, 2.4802e-02, -2.2351e-02, 1.83e-03, 3.7414e-03, -1.8268e-03, 0.0, 0.0, 0.0),
    4: (-14.634, 5.9394e-02, -9.8088e-02, 1.2618e-01, -1.0182e-01, 4.3834e-02, -7.4015e-03, 0.0, 0.0, 0.0),
    5: (-2.9952, -6.0565e-03, 4.0392e-03, 3.7047e-02, -4.275e-02, 2.0913e-02, -3.3448e-03, 0.0, 0.0, 0.0),
    7: (16.144, -9.9918e-02, 4.9263e-02, -7.5155e-02, 2.095e-02, 1.2686e-02, -5.2957e-03, 0.0, 0.0, 0.0),
    8: (-81.363, -3.2133e-02, -1.0386e-01, 1.4985e-01, -2.0973e-01, 1.4265e-01, -3.1714e-02, 0.0, 0.0, 0.0),
    9: (-30.92, -7.8849e-02, 3.3178e-02, -2.6017e-02, -4.8983e-02, 5.3044e-02, -1.2344e-02, 0.0, 0.0, 0.0),
    10: (-1.134, -1.2977e-01, 1.1565e-01, -6.7852e-02, 1.9636e-02, -4.5861e-03, 9.4237e-04, 0.0, 0.0, 0.0),
    11: (-2.7404, -6.3418e-02, 7.95e-02, -2.6014e-02, -3.9661e-03, 8.5646e-03, -3.0611e-03, 3.4064e-04, 0.0, 0.0),
    12: (-0.64856, -5.9835e-02, 1.2042e-01, -9.1743e-02, 4.5031e-02, -1.1075e-02, 1.148e-03, -3.0542e-05, 0.0, 0.0),
    13: (-7.012, 1.1882e-01, -1.7961e-01, 1.383e-01, -8.6405e-02, 3.9901e-02, -1.252e-02, 2.4433e-03, -2.6116e-04, 1.1524e-05),
    14: (-0.49462, 4.4282e-02, -1.0596e-01, 5.4846e-02, -1.6337e-02, 2.7659e-03, -1.8576e-04, -1.5912e-05, 3.5254e-06, -1.7131e-07),
    15: (-14.27, -1.9972e-01, 1.0754e-01, -5.4035e-02, 2.2875e-02, -6.3396e-03, 1.0818e-03, -1.1031e-04, 6.1863e-06, -1.4705e-07),
    16: (-5.7426, -1.2859e-01, 6.9637e-02, -3.3344e-02, 1.1935e-02, -2.9459e-03, 4.7533e-04, -4.7085e-05, 2.5776e-06, -5.9499e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10838173B2/embodiment-8")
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
