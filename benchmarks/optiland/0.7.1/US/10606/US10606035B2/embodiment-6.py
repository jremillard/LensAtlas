"""US10606035B2/embodiment-6: miniature camera lens, 7 elements, 3.92 mm, f/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.92 / 1.54

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.46, None),  # 1: stop
    (1.811, 0.682, (1.545, 56)),
    (4.242, 0.115, None),
    (2.917, 0.23, (1.669, 19.5)),
    (2.204, 0.212, None),  # 5
    (3.578, 0.442, (1.544, 56)),
    (15.059, -0.153, None),
    (INF, 0.384, None),
    (-52.871, 0.304, (1.669, 19.5)),
    (9.953, 0.106, None),  # 10
    (-3.995, 0.439, (1.566, 37.4)),
    (-1.54, 0.069, None),
    (5.264, 0.341, (1.669, 19.5)),
    (4.441, 0.39, None),
    (3.079, 0.36, (1.566, 37.4)),  # 15
    (1.269, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.341, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0094536, -2.4715e-03, -5.3775e-04, 6.3262e-03, -1.7431e-02, 1.399e-02, -5.0098e-03, 0.0, 0.0, 0.0),
    3: (-0.25542, -1.0957e-01, 8.7127e-02, -6.478e-02, 2.6954e-02, -6.4491e-03, 4.0147e-05, 0.0, 0.0, 0.0),
    4: (-46.454, -3.1358e-02, -1.8883e-01, 4.6495e-01, -4.8556e-01, 2.6122e-01, -5.6546e-02, 0.0, 0.0, 0.0),
    5: (-20.116, 1.9062e-02, -1.3659e-01, 2.1178e-01, -6.7025e-02, -7.8871e-02, 6.0261e-02, 0.0, 0.0, 0.0),
    6: (-35.054, 3.2536e-02, -1.0786e-01, -1.0401e-02, 1.0937e-01, -1.5243e-01, 7.1805e-02, 0.0, 0.0, 0.0),
    7: (-76.395, -7.933e-02, -1.1348e-03, -1.0639e-01, 7.7006e-02, -1.6906e-02, 0.0, 0.0, 0.0, 0.0),
    9: (69.81, -2.5558e-01, 9.087e-02, -1.9343e-01, 1.441e-01, 2.0349e-01, -3.0122e-01, 1.009e-01, 0.0, 0.0),
    10: (-89.551, -3.2849e-01, 7.7567e-01, -1.9702e+00, 2.5962e+00, -1.7871e+00, 6.1193e-01, -8.2195e-02, 0.0, 0.0),
    11: (8.2993, -1.8244e-01, 1.2304e+00, -3.0702e+00, 4.0137e+00, -3.0039e+00, 1.2767e+00, -2.804e-01, 2.3858e-02, 0.0),
    12: (-1.2392, 1.9668e-01, -5.1343e-01, 9.1278e-01, -9.5064e-01, 5.509e-01, -1.6282e-01, 1.9125e-02, 0.0, 0.0),
    13: (5.3552, 3.2127e-01, -1.0309e+00, 1.497e+00, -1.4103e+00, 8.2966e-01, -2.8173e-01, 4.1063e-02, 2.2667e-03, -9.7151e-04),
    14: (-2.2336, 1.9709e-01, -5.6038e-01, 6.6501e-01, -5.1994e-01, 2.7311e-01, -9.4696e-02, 2.0686e-02, -2.5637e-03, 1.3673e-04),
    15: (-24.424, -3.3021e-01, 2.1461e-01, -1.8996e-01, 1.5512e-01, -7.5967e-02, 2.182e-02, -3.6618e-03, 3.3407e-04, -1.2833e-05),
    16: (-6.1065, -2.3159e-01, 1.7293e-01, -1.1485e-01, 5.8194e-02, -2.0132e-02, 4.53e-03, -6.3192e-04, 4.9458e-05, -1.654e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10606035B2/embodiment-6")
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
