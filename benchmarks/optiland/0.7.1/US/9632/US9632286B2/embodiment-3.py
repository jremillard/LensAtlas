"""US9632286B2/embodiment-3: miniature camera lens, 4 elements, 2.325 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 2.325 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.04799, None),  # 1: stop
    (1.68806, 0.63764, (1.544, 56.09)),
    (-37.93145, 0.20745, None),
    (37.9801, 0.20339, (1.642, 22.46)),
    (4.76699, 0.16198, None),  # 5
    (-0.94948, 0.39462, (1.544, 56.09)),
    (-0.68242, 0.025, None),
    (1.46476, 0.57257, (1.544, 56.09)),
    (0.9057, 0.28828, None),
    (INF, 0.22, (1.517, 64.13)),  # 10
    (INF, 0.67999, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-34.25515, 7.257719e-01, -2.910023e+00, 7.983636e+00, -1.52031e+01, 1.678319e+01, -9.669524e+00, 0.0, 0.0, 0.0),
    3: (-0.00000000005223, -6.178485e-01, 1.974362e+00, -1.184693e+01, 3.474212e+01, -4.821522e+01, 2.702001e+01, -2.64646e+00, 0.0, 0.0),
    4: (0.0, -1.614845e+00, 7.960499e+00, -6.078987e+01, 2.33709e+02, -4.392183e+02, 4.015331e+02, -1.436587e+02, 0.0, 0.0),
    5: (-0.191248, -1.271938e+00, 8.648249e+00, -3.887624e+01, 9.228729e+01, -1.161396e+02, 7.457293e+01, -1.953453e+01, 0.0, 0.0),
    6: (-0.09247001, 1.561938e-01, 8.279597e+00, -3.279096e+01, 6.006395e+01, -6.016423e+01, 3.381283e+01, -8.683174e+00, 0.0, 0.0),
    7: (-5.289811, -1.169554e+00, 5.036631e+00, -1.205612e+01, 1.525972e+01, 5.602726e+00, -5.549215e+01, 8.417923e+01, -5.397398e+01, 1.264502e+01),
    8: (0.0, -1.097009e-01, -1.137933e+00, 3.525612e+00, -6.538483e+00, 7.65833e+00, -5.707272e+00, 2.616814e+00, -6.692867e-01, 7.26281e-02),
    9: (-3.909467, -2.851778e-01, 4.816995e-01, -7.313012e-01, 7.594586e-01, -5.319986e-01, 2.453402e-01, -7.095585e-02, 1.160519e-02, -8.164472e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9632286B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
