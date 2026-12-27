"""US9746645B1/embodiment-2: miniature camera lens, 6 elements, 5.707 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.707 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.036, None),  # 1: stop
    (6.036213574, 0.518, (1.545, 55.96)),
    (13.24304845, 0.0, None),
    (INF, 0.232, None),
    (-62.64279364, 0.844, (1.545, 55.96)),  # 5
    (-3.923832597, 0.102, None),
    (70.09073414, 0.375, (1.642, 22.46)),
    (5.713407208, 0.425, None),
    (5.410297655, 0.56, (1.545, 55.96)),
    (5.224726374, 0.665, None),  # 10
    (-4.801579402, 1.6, (1.545, 55.96)),
    (-2.097031856, 0.1, None),
    (3.305317037, 1.267, (1.642, 22.46)),
    (1.908023909, 1.125, None),
    (INF, 0.5, (1.517, 64.13)),  # 15
    (INF, 1.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-63.14185, 3.066417e-02, -3.762153e-02, 2.535718e-02, -1.245126e-02, 3.593934e-03, -5.657961e-04, 3.889798e-05, 1.181643e-09),
    3: (0.0, -2.026618e-02, 3.044264e-03, -8.016835e-03, 5.577652e-03, -2.047977e-03, 4.019777e-04, -3.091256e-05, 0.0),
    5: (0.0, -1.198953e-02, -1.876255e-03, 9.863063e-04, 1.133218e-05, -8.343584e-06, 0.0, 0.0, 0.0),
    6: (0.0, 1.131874e-02, -9.448153e-03, 3.731846e-03, -9.04845e-04, 8.306695e-05, 0.0, 0.0, 0.0),
    7: (0.0, -3.866908e-03, 1.826628e-03, -5.681795e-03, 3.611902e-03, -1.290856e-03, 2.302359e-04, -1.575421e-05, 0.0),
    8: (-14.67947, -1.15261e-02, 7.676436e-03, -4.225298e-03, 1.27206e-03, -2.433736e-04, 2.697043e-05, -1.264532e-06, 0.0),
    9: (0.0, -3.927873e-02, 1.542999e-02, -7.616286e-03, 2.166137e-03, -3.449169e-04, 2.978784e-05, -1.085498e-06, 0.0),
    10: (0.0, -2.578269e-02, 8.299765e-03, -3.230507e-03, 7.545547e-04, -9.969535e-05, 5.774231e-06, -7.830634e-08, 0.0),
    11: (-3.962856, 2.833879e-03, 9.883642e-04, -1.364585e-03, 6.138207e-04, -1.190701e-04, 9.469514e-06, -2.401092e-07, 0.0),
    12: (-1.579952, 9.325784e-04, -3.914018e-03, 8.656147e-04, -9.87533e-05, 6.901586e-06, -2.460903e-07, 7.458309e-09, 0.0),
    13: (-1.865914, -9.773955e-03, -3.299692e-03, 1.102619e-03, -1.547388e-04, 1.148136e-05, -4.394548e-07, 6.786033e-09, 0.0),
    14: (-0.9290915, -4.021916e-02, 4.526607e-03, -3.708414e-04, 1.9159e-05, -5.97263e-07, 1.0197e-08, -7.357219e-11, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9746645B1/embodiment-2")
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
