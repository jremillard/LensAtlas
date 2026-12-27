"""US9864165B2/embodiment-10: miniature camera lens, 5 elements, 6.36 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.36 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.637, 0.89, (1.544, 55.9)),  # 1
    (-21.736, 0.014, None),
    (INF, 0.036, None),  # 3: stop
    (-31.605, 0.3, (1.639, 23.5)),
    (2.676, 0.528, None),  # 5
    (6.34, 0.486, (1.639, 23.5)),
    (-97.8, 0.493, None),
    (-4.862, 0.35, (1.544, 55.9)),
    (-100.0, 1.223, None),
    (-3.279, 0.513, (1.535, 55.7)),  # 10
    (-9.921, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.497, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.5537, 1.3003e-01, -7.4036e-02, 8.2801e-02, -8.3011e-02, 4.8431e-02, -1.2399e-02),
    2: (10.013, -1.1465e-01, 3.9974e-01, -7.9575e-01, 9.6617e-01, -6.1874e-01, 1.5507e-01),
    4: (69.603, -1.841e-01, 6.2294e-01, -1.1671e+00, 1.4533e+00, -9.843e-01, 2.659e-01),
    5: (5.1169, -1.3757e-01, 3.5013e-01, -6.001e-01, 8.7491e-01, -7.2029e-01, 2.1608e-01),
    6: (-24.36, -6.2069e-02, 6.0099e-02, 1.1507e-01, -8.48e-02, 1.0786e-02, 0.0),
    7: (90.0, -1.031e-01, 1.1527e-01, -1.8153e-02, 9.5627e-02, -5.718e-02, 0.0),
    8: (15.389, -2.1835e-01, 9.8591e-02, 1.5329e-01, -1.589e-01, 5.4126e-02, -9.306e-03),
    9: (-8.3513, -1.3284e-01, 9.4205e-02, 3.1151e-02, -5.951e-02, 2.2742e-02, -2.9069e-03),
    10: (0.90509, -6.1503e-02, 3.2047e-02, -5.0339e-03, -2.8861e-04, 2.3711e-04, -2.125e-05),
    11: (9.4081, -7.1742e-02, 3.2444e-02, -1.1851e-02, 2.9732e-03, -4.8532e-04, 3.6592e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864165B2/embodiment-10")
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
