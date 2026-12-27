"""US11668898B2/embodiment-3: miniature camera lens, 5 elements, 3.05 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.05 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.26, None),  # 1: stop
    (0.952, 0.39, (1.534, 55.9)),
    (2.432, 0.17, None),
    (-54.178, 0.2, (1.66, 20.4)),
    (-26.24, 0.086, None),  # 5
    (INF, 0.158, None),
    (-2.59, 0.346, (1.705, 14)),
    (-6.427, 0.238, None),
    (5.951, 0.516, (1.534, 55.9)),
    (-4.64, 0.623, None),  # 10
    (-42.005, 0.292, (1.566, 37.4)),
    (2.002, 0.25, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.136, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.5325, 1.3492e+00, -4.238e+00, 1.4639e+01, -3.378e+01, 4.667e+01, -2.7687e+01, 0.0, 0.0, 0.0),
    3: (0.0, -2.1158e-03, 4.5894e-01, -5.019e+00, 3.007e+01, -1.0535e+02, 1.9698e+02, -1.5776e+02, 0.0, 0.0),
    4: (0.0, -8.2518e-02, 2.7994e-01, -2.85e+00, 2.5296e+01, -1.0401e+02, 2.1464e+02, -1.8398e+02, 0.0, 0.0),
    5: (0.0, -8.2994e-03, -5.7708e-03, 4.634e+00, -3.9303e+01, 2.855e+02, -1.3065e+03, 3.6318e+03, -5.5692e+03, 3.7268e+03),
    7: (0.0, -4.7884e-01, 2.7897e+00, -3.093e+01, 2.4892e+02, -1.2879e+03, 4.2063e+03, -8.327e+03, 9.0658e+03, -4.1457e+03),
    8: (0.0, -4.9355e-01, 1.2856e+00, -4.2851e+00, 1.4451e+01, -3.5324e+01, 5.9352e+01, -6.339e+01, 3.7769e+01, -9.4528e+00),
    9: (0.0, -5.1556e-01, 7.0077e-01, -1.706e+00, 3.4805e+00, -4.2867e+00, 3.246e+00, -1.4959e+00, 3.8281e-01, -4.1247e-02),
    10: (7.4546, -1.8282e-01, 1.7329e-01, -3.5258e-01, 5.0367e-01, -2.8252e-01, -4.4625e-03, 7.072e-02, -2.8114e-02, 3.5565e-03),
    11: (0.0, -4.3284e-01, 1.8087e-01, 9.575e-02, -1.1704e-01, 4.9665e-02, -1.1513e-02, 1.544e-03, -1.1273e-04, 3.4759e-06),
    12: (-1.312, -3.0931e-01, 1.5489e-01, -2.9197e-02, -1.2787e-02, 1.0094e-02, -2.9938e-03, 4.7136e-04, -3.8772e-05, 1.3083e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-3")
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
