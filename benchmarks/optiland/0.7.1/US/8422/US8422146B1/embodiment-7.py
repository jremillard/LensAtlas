"""US8422146B1/embodiment-7: miniature camera lens, 4 elements, 3.18 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.18 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.43169, 0.457, (1.544, 55.9)),  # 1
    (-100.0, 0.033, None),
    (INF, 0.226, None),  # 3: stop
    (-10.7147, 0.3, (1.632, 23.4)),
    (9.6496, 0.452, None),  # 5
    (-1.78525, 0.763, (1.53, 55.8)),
    (-0.67048, 0.349, None),
    (-1.17322, 0.28, (1.544, 55.9)),
    (2.4213, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.8963, 4.45023e-01, -9.6197e-01, 1.89112e+00, -2.79181e+00, 2.09844e+00, -7.36956e-01),
    2: (-100.0, -4.26665e-02, 1.48804e-01, -1.11896e+00, 3.64404e+00, -9.55645e+00, 1.12748e+01),
    4: (0.0, 8.74636e-02, 9.57056e-01, -9.39319e+00, 4.1314e+01, -9.32008e+01, 8.52417e+01),
    5: (97.8702, 2.4161e-01, -4.85497e-01, 2.30553e+00, -7.99861e+00, 1.27674e+01, -7.85589e+00),
    6: (4.18496, -5.84374e-02, 1.31802e-01, -1.05988e+00, 5.09696e+00, -8.41501e+00, 5.37291e+00),
    7: (-3.95147, -6.37487e-01, 1.08254e+00, -1.5299e+00, 1.22001e+00, -3.15281e-01, -2.85181e-02),
    8: (-12.4981, -1.37801e-01, 4.85122e-02, 3.56839e-02, -2.56507e-02, 5.94397e-03, -4.89634e-04),
    9: (-7.69532, -1.69658e-01, 8.7258e-02, -3.70885e-02, 9.0205e-03, -1.05072e-03, 4.67146e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8422146B1/embodiment-7")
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
