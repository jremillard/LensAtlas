"""US9013808B2/table-1: miniature camera lens, 6 elements, 3.91 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.91 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.527, 0.504, (1.535, 56.3)),  # 1
    (-10.63, -0.004, None),
    (INF, 0.074, None),  # 3: stop
    (-8.657, 0.25, (1.634, 23.8)),
    (7.147, 0.487, None),  # 5
    (-7.332, 0.254, (1.634, 23.8)),
    (290.992, 0.182, None),
    (-2.631, 0.499, (1.544, 55.9)),
    (-1.413, 0.084, None),
    (-2.544, 0.512, (1.544, 55.9)),  # 10
    (-1.149, 0.258, None),
    (-2.701, 0.6, (1.535, 56.3)),
    (1.666, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.388, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.2701, 2.2207e-01, -2.0845e-01, 2.2134e-01, -1.8346e-01, -1.7738e-03, -2.0742e-02),
    2: (24.064, -8.9188e-03, 4.5693e-02, -2.3063e-01, 4.0526e-01, -5.6529e-01, 3.206e-01),
    4: (34.638, 1.1199e-02, 4.3721e-02, 2.7722e-01, -9.7712e-01, 1.4225e+00, -6.99e-01),
    5: (-28.853, -5.3732e-03, 6.5334e-02, 1.2984e-01, -3.5126e-01, 4.5837e-01, -1.1412e-01),
    6: (-1.0, -3.0733e-01, -1.2867e-01, 3.77e-01, -4.4963e-01, 3.4949e-01, 0.0),
    7: (-50.0, -1.8941e-01, -4.0718e-02, 1.3193e-01, -6.7261e-02, 2.993e-02, 0.0),
    8: (3.4541, 5.6955e-02, 8.0441e-02, -2.0499e-01, 2.9243e-01, -1.8032e-01, 4.378e-02),
    9: (-0.68492, 1.1319e-02, 1.6964e-02, 9.4847e-03, 4.4562e-03, 0.0, 0.0),
    10: (0.94504, 8.6003e-03, -5.773e-03, -1.6335e-03, 3.4666e-03, 0.0, 0.0),
    11: (-4.8606, -1.1731e-01, 1.5331e-01, -1.374e-01, 6.8902e-02, -1.4837e-02, 8.7228e-04),
    12: (-4.3806, -1.0555e-02, -2.5302e-02, 1.2425e-02, -9.3767e-04, -1.6817e-04, 1.0664e-05),
    13: (-10.095, -5.9176e-02, 1.8968e-02, -7.0289e-03, 1.6479e-03, -2.219e-04, 1.2652e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9013808B2/table-1")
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
