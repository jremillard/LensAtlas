"""US9581789B2/embodiment-8: miniature camera lens, 5 elements, 5.39 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.39 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.429, 0.684, (1.544, 55.9)),  # 1
    (-77.885, 0.01, None),
    (INF, 0.04, None),  # 3: stop
    (-39.429, 0.3, (1.639, 23.5)),
    (2.913, 0.703, None),  # 5
    (4.201, 0.398, (1.639, 23.5)),
    (7.413, 0.555, None),
    (-2.35, 0.4, (1.544, 55.9)),
    (-3.173, 0.488, None),
    (-8.155, 0.401, (1.535, 55.7)),  # 10
    (3.656, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.5467, 2.5418e-01, -2.4437e-01, 2.088e-01, -1.8718e-01, 7.7978e-02, -1.8478e-02),
    2: (10.013, -2.354e-01, 6.1158e-01, -1.3574e+00, 2.1793e+00, -1.9165e+00, 6.5028e-01),
    4: (69.603, -2.1386e-01, 8.9229e-01, -1.874e+00, 3.1607e+00, -2.8719e+00, 1.0092e+00),
    5: (10.035, -4.9082e-02, 3.3411e-01, -2.7399e-01, -1.5385e-01, 1.255e+00, -1.3476e+00),
    6: (-24.36, -7.791e-02, -1.2983e-01, 6.0743e-01, -4.4051e-01, 9.1836e-02, 0.0),
    7: (-39.936, -1.6815e-01, -6.1882e-02, 2.4615e-01, 2.0401e-01, -1.8775e-01, 0.0),
    8: (2.2456, 1.0473e-01, -9.0265e-01, 4.739e-01, 1.6123e+00, -2.0464e+00, 6.9585e-01),
    9: (-14.124, 3.4598e-01, -1.0408e+00, 1.3353e+00, -8.4742e-01, 2.641e-01, -3.2895e-02),
    10: (-30.237, 9.1088e-02, -1.3897e-01, 1.1706e-01, -5.3348e-02, 1.2249e-02, -1.154e-03),
    11: (-90.0, -5.8393e-02, 2.9158e-02, -5.8927e-03, -7.2236e-05, -2.6351e-07, 1.7284e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-8")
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
