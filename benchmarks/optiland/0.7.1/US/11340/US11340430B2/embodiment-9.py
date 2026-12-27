"""US11340430B2/embodiment-9: miniature camera lens, 9 elements, 7.91 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.91 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.806, None),  # 1: stop
    (1.956, 0.791, (1.544, 56)),
    (4.388, 0.035, None),
    (4.281, 0.618, (1.544, 56)),
    (-16.746, 0.035, None),  # 5
    (-19.794, 0.318, (1.544, 56)),
    (-16.117, 0.036, None),
    (-704.97, 0.22, (1.65, 21.8)),
    (4.542, 0.37, None),
    (6.518, 0.25, (1.566, 37.4)),  # 10
    (2.98, 0.18, None),
    (INF, 0.336, None),
    (94.505, 0.26, (1.705, 14)),
    (6.513, 0.196, None),
    (-28.56, 0.28, (1.68, 18.4)),  # 15
    (-5.637, 0.501, None),
    (-5.292, 0.3, (1.544, 56)),
    (8.888, 0.595, None),
    (-45.74, 0.928, (1.705, 14)),
    (-12.483, 0.3, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.245, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.18549, -1.6424e-04, -1.1346e-03, 3.9217e-04, -5.1517e-04, 3.6404e-04, -2.0122e-04, 3.2768e-05),
    3: (-0.029534, 1.265e-02, -5.2591e-02, 8.1823e-02, -5.4826e-02, 1.3421e-02, 5.542e-04, -4.5161e-04),
    4: (0.16783, 1.0398e-02, -5.5053e-02, 9.3647e-02, -6.62e-02, 1.8983e-02, -7.9181e-04, -3.0025e-04),
    5: (-83.288, -2.3901e-02, 4.83e-02, -2.4992e-02, -9.3294e-03, 1.6279e-02, -7.5082e-03, 1.3423e-03),
    6: (32.245, -6.4831e-03, 2.9401e-02, -2.9146e-02, 7.555e-03, 4.2301e-03, -3.4924e-03, 8.3267e-04),
    7: (-90.0, 2.6603e-02, -1.0012e-01, 1.809e-01, -1.6787e-01, 8.5578e-02, -2.3075e-02, 2.7621e-03),
    8: (-90.0, -2.1682e-03, 3.7806e-02, 2.1968e-02, -3.2594e-02, 1.1973e-02, -1.9385e-03, 2.7638e-04),
    9: (-49.893, 4.6465e-02, 8.8109e-02, -1.13e-01, 1.6694e-01, -1.4393e-01, 8.7598e-02, -2.474e-02),
    10: (7.6833, -1.1222e-01, 1.808e-01, -2.1029e-01, 2.3217e-01, -1.2641e-01, 3.4221e-02, -1.7155e-03),
    11: (1.811, -1.3717e-01, 1.7618e-01, -2.7734e-01, 3.2731e-01, -2.493e-01, 1.1224e-01, -2.0879e-02),
    13: (-39.402, -2.6485e-01, 2.2985e-01, -4.651e-01, 5.4847e-01, -5.6076e-01, 3.6624e-01, -9.8571e-02),
    14: (21.676, -3.4358e-01, 3.0926e-01, -3.3973e-01, 2.775e-01, -1.4772e-01, 5.3691e-02, -9.6782e-03),
    15: (88.081, -1.4604e-01, -1.4758e-02, 2.9473e-01, -3.0329e-01, 1.4018e-01, -3.1616e-02, 2.774e-03),
    16: (-2.0619, 3.6605e-03, -7.7043e-02, 2.0624e-01, -1.7631e-01, 7.3106e-02, -1.5223e-02, 1.2755e-03),
    17: (-78.363, -1.0022e-01, 6.3927e-02, -4.8645e-02, 3.0813e-02, -1.0501e-02, 1.3939e-03, -1.5125e-05),
    18: (-48.886, -1.0669e-01, 6.026e-02, -3.9119e-02, 1.7652e-02, -4.363e-03, 4.8631e-04, -1.4704e-05),
    19: (-41.538, -7.6618e-02, 3.5648e-02, -1.7575e-02, 5.1516e-03, -8.0838e-04, 6.8219e-05, -2.5324e-06),
    20: (10.737, -9.6969e-02, 4.3438e-02, -1.6243e-02, 3.9576e-03, -5.9649e-04, 4.7179e-05, -1.2504e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11340430B2/embodiment-9")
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
