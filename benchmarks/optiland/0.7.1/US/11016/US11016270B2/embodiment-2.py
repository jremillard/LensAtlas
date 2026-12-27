"""US11016270B2/embodiment-2: wide-angle lens, 7 elements, 3.52 mm, f/1.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.52 / 1.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.244, 0.387, (1.544, 56)),  # 1
    (3.961, 0.054, None),
    (INF, 0.209, None),  # 3: stop
    (INF, 0.464, (1.544, 56)),
    (-2.554, -0.107, None),  # 5
    (INF, 0.137, None),
    (7.217, 0.26, (1.688, 18.7)),
    (3.14, 0.226, None),
    (-16.023, 0.44, (1.57, 39)),
    (2.95, 0.03, None),  # 10
    (1.613, 0.325, (1.544, 56)),
    (8.788, 0.203, None),
    (-3.86, 0.81, (1.544, 56)),
    (-1.131, 0.039, None),
    (3.698, 0.632, (1.544, 56)),  # 15
    (0.857, 0.729, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.1177, -1.6302e-03, 3.0177e-02, -2.2093e-01, 4.1087e-01, -4.3626e-01, 2.1965e-01, -3.8944e-02),
    2: (-3.0072, -4.2634e-02, -6.8731e-02, 5.1198e-02, -1.3428e-01, 1.9426e-01, -1.4869e-01, 5.8487e-02),
    4: (0.0, -7.5544e-02, -4.5412e-02, -2.4094e-02, -1.3851e-01, 5.0208e-01, -5.1348e-01, 1.8712e-01),
    5: (-5.4429, 1.2602e-03, -7.2534e-01, 2.1575e+00, -3.6591e+00, 3.6839e+00, -2.0422e+00, 4.7607e-01),
    7: (-12.198, 4.4322e-02, -6.8299e-01, 1.6951e+00, -2.4458e+00, 2.1851e+00, -1.1383e+00, 2.5651e-01),
    8: (-1.6006, 5.3655e-03, -1.584e-01, 1.593e-01, -3.8211e-02, -4.1699e-02, 2.6171e-02, -3.5176e-03),
    9: (-99.0, -5.7957e-02, 2.5303e-01, -4.9679e-01, 4.8487e-01, -2.8743e-01, 1.0252e-01, -1.593e-02),
    10: (-39.52, -2.9735e-01, 5.0821e-01, -6.4404e-01, 5.2359e-01, -2.7623e-01, 7.936e-02, -8.6616e-03),
    11: (-8.2419, -3.8929e-02, 1.6151e-01, -5.2608e-01, 6.1659e-01, -3.5673e-01, 1.0011e-01, -1.0764e-02),
    12: (15.383, 3.3283e-01, -4.6182e-01, 2.3797e-01, -1.6818e-02, -4.4007e-02, 1.9002e-02, -2.362e-03),
    13: (-25.189, 1.7451e-01, -2.3119e-01, 2.5442e-01, -1.902e-01, 7.6643e-02, -1.5264e-02, 1.1907e-03),
    14: (-1.6086, 1.8307e-01, -2.8666e-01, 2.4174e-01, -1.1189e-01, 2.9585e-02, -4.1541e-03, 2.3765e-04),
    15: (-99.0, -4.3883e-02, -2.0946e-01, 2.331e-01, -1.3062e-01, 4.0157e-02, -6.2209e-03, 3.7753e-04),
    16: (-4.1449, -8.3562e-02, 3.2056e-02, -8.3235e-03, 1.2957e-03, -1.1532e-04, 5.0404e-06, -7.1597e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11016270B2/embodiment-2")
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
