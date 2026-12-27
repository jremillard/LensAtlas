"""US9726857B2/embodiment-6: miniature camera lens, 6 elements, 6.1 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.1 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.65, None),  # 1: stop
    (1.735, 1.244, (1.544, 55.9)),
    (-9.747, 0.05, None),
    (-42.502, 0.25, (1.639, 23.5)),
    (3.436, 0.05, None),  # 5
    (2.84, 0.28, (1.639, 23.5)),
    (2.314, 0.735, None),
    (35.286, 0.28, (1.544, 55.9)),
    (3.686, 0.206, None),
    (-3.363, 0.34, (1.639, 23.5)),  # 10
    (-3.589, 0.305, None),
    (3.628, 0.614, (1.639, 23.5)),
    (4.8, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.833, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.21702, -1.0567e-02, 2.1052e-02, -5.7491e-02, 7.3458e-02, -5.3025e-02, 1.9989e-02, -3.1967e-03),
    3: (-8.8681, -1.9046e-01, 5.2434e-01, -7.3043e-01, 6.2212e-01, -3.2186e-01, 9.0264e-02, -1.0081e-02),
    4: (-90.0, -2.8245e-01, 7.3202e-01, -1.0249e+00, 8.9174e-01, -4.7157e-01, 1.3435e-01, -1.4232e-02),
    5: (0.26828, -1.4732e-01, 2.6295e-01, -3.2461e-01, 2.1809e-01, -6.9822e-02, -9.8e-03, 1.108e-02),
    6: (-2.8095, -2.6793e-02, -2.0693e-02, 2.2285e-03, -1.5008e-02, -3.93e-03, 0.0, 0.0),
    7: (-0.61153, 9.0442e-04, 9.1173e-02, -2.5411e-01, 4.4494e-01, -4.0791e-01, 1.8867e-01, -3.1121e-02),
    8: (-90.0, -1.6956e-01, 1.7129e-01, -4.4622e-01, 8.0148e-01, -7.5357e-01, 3.5542e-01, -6.6293e-02),
    9: (-90.0, 8.1436e-02, -3.1562e-02, -2.2799e-01, 4.3806e-01, -3.5251e-01, 1.3565e-01, -2.0577e-02),
    10: (-88.179, -1.9743e-01, 7.4894e-01, -1.1991e+00, 1.1283e+00, -6.2312e-01, 1.8645e-01, -2.3459e-02),
    11: (2.8303, -1.4546e-01, 3.1016e-01, -2.2718e-01, 9.7856e-02, -1.6984e-02, -2.1277e-03, 8.0872e-04),
    12: (-34.319, -2.2522e-01, 1.7874e-01, -8.025e-02, 2.3186e-02, -4.7649e-03, 7.0964e-04, -5.5612e-05),
    13: (-13.097, -1.6064e-01, 9.7712e-02, -4.4608e-02, 1.5078e-02, -3.5419e-03, 4.8806e-04, -2.9109e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726857B2/embodiment-6")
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
