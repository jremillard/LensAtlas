"""US11668898B2/embodiment-11: wide-angle lens, 5 elements, 2.86 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.449, 0.499, (1.544, 56)),
    (3.71, 0.293, None),
    (90.621, 0.387, (1.544, 56)),
    (-6.536, -0.171, None),  # 5
    (INF, 0.347, None),
    (-3.125, 0.311, (1.705, 14)),
    (11.926, 0.101, None),
    (6.022, 0.712, (1.559, 40.4)),
    (-0.693, 0.127, None),  # 10
    (-232.249, 0.33, (1.544, 56)),
    (0.668, 0.7, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.0193, 7.3002e-02, 1.1309e-01, -4.5595e-01, 8.2118e-01, -6.5047e-01, 0.0, 0.0, 0.0, 0.0),
    3: (-29.792, 5.8687e-02, -2.3432e-01, 3.0653e-01, -6.9312e-01, 6.6106e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.345e-01, 6.8309e-01, -5.8317e+00, 1.8027e+01, -3.0382e+01, 1.8695e+01, 0.0, 0.0, 0.0),
    5: (-90.0, -2.2391e-01, -2.8572e-01, 5.356e-01, -2.3826e+00, 3.4024e+00, -1.4939e+00, 0.0, 0.0, 0.0),
    7: (4.3558, -2.6728e-01, -3.3203e-01, 2.176e+00, -6.7983e+00, 9.5258e+00, -4.6761e+00, 0.0, 0.0, 0.0),
    8: (-1.0, -4.3563e-01, 4.5522e-01, -3.7603e-01, 8.4752e-02, 7.9352e-02, -3.0864e-02, 0.0, 0.0, 0.0),
    9: (0.0049311, -3.3079e-01, 5.0955e-01, -9.8686e-01, 1.4264e+00, -1.2702e+00, 5.8679e-01, -1.0542e-01, 0.0, 0.0),
    10: (-4.3065, -2.955e-01, 5.3001e-01, -8.6487e-01, 9.249e-01, -5.2109e-01, 1.449e-01, -1.5839e-02, 0.0, 0.0),
    11: (0.0, -2.4055e-01, 7.6282e-02, 1.8613e-02, -2.4161e-03, -9.5933e-03, 5.1562e-03, -1.1769e-03, 1.3106e-04, -5.8592e-06),
    12: (-5.2822, -1.837e-01, 1.4852e-01, -9.4476e-02, 4.3165e-02, -1.3591e-02, 2.8355e-03, -3.7156e-04, 2.7569e-05, -8.8152e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668898B2/embodiment-11")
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
