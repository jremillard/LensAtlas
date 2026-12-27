"""US11249283B2/embodiment-1: miniature camera lens, 6 elements, 3.78 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.78 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.084, 0.2, (1.66, 20.3)),  # 1
    (1.791, 0.51, None),
    (INF, -0.324, None),  # 3: stop
    (1.455, 0.613, (1.544, 55.9)),
    (94.996, 0.05, None),  # 5
    (13.73, 0.2, (1.66, 20.3)),
    (4.915, 0.508, None),
    (5.242, 0.233, (1.66, 20.3)),
    (5.376, 0.357, None),
    (-43.17, 0.453, (1.66, 20.3)),  # 10
    (-155.578, 0.291, None),
    (2.141, 0.698, (1.534, 55.9)),
    (1.336, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.361, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.9719, -7.9333e-02, -1.0355e-02, -6.3745e-03, 3.0981e-02, -1.9102e-02, 3.5459e-03, 0.0),
    2: (-4.8397, -7.342e-02, -5.4323e-02, 5.4645e-02, 1.3789e-02, -3.2493e-02, 1.2068e-02, -1.2562e-03),
    4: (-0.94822, 4.6459e-04, -2.1315e-02, 1.1726e-01, -2.2165e-01, 2.2595e-01, -9.8579e-02, 0.0),
    5: (-89.985, -9.4213e-02, 2.0325e-01, -3.3116e-01, 3.6416e-01, -2.2466e-01, 4.3511e-02, 0.0),
    6: (-90.0, -1.5885e-01, 3.4448e-01, -4.4879e-01, 4.8834e-01, -3.3313e-01, 1.0224e-01, 0.0),
    7: (-52.358, -1.8004e-02, 1.2518e-01, -8.733e-02, 7.0683e-02, -6.2646e-02, 3.9516e-02, 0.0),
    8: (-76.687, -8.2194e-02, 5.1517e-02, -4.0894e-01, 1.0407e+00, -1.4644e+00, 1.0416e+00, -3.0347e-01),
    9: (20.0, -1.4356e-01, 3.2163e-02, -1.3553e-01, 1.7938e-01, -1.4575e-01, 4.7212e-02, 0.0),
    10: (-50.0, -5.1049e-02, 9.8286e-03, 7.5016e-02, -5.2434e-01, 7.5954e-01, -5.0258e-01, 1.2315e-01),
    11: (-1.0, -2.0088e-01, 4.2961e-01, -5.7488e-01, 4.3217e-01, -1.9502e-01, 4.8607e-02, -5.0325e-03),
    12: (-18.003, -2.5902e-01, 2.0635e-01, -1.206e-01, 4.3956e-02, -9.1216e-03, 9.9822e-04, -4.5149e-05),
    13: (-6.3126, -8.4289e-02, 3.5247e-02, -9.7627e-03, 1.0664e-03, 5.8947e-05, -2.3436e-05, 1.4618e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11249283B2/embodiment-1")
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
