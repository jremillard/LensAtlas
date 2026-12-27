"""US9588318B2/embodiment-4: miniature camera lens, 6 elements, 4.61 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.61 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.419, None),  # 1: stop
    (1.727, 0.606, (1.544, 55.9)),
    (8.032, 0.068, None),
    (4.337, 0.25, (1.639, 23.5)),
    (2.348, 0.287, None),  # 5
    (7.671, 0.642, (1.544, 55.9)),
    (-289.604, 0.416, None),
    (-18.804, 0.304, (1.639, 23.5)),
    (40.78, 0.178, None),
    (4.453, 0.494, (1.639, 23.5)),  # 10
    (4.533, 0.297, None),
    (2.684, 0.862, (1.544, 55.9)),
    (1.871, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.307, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.62785, -1.1984e-02, -2.4903e-02, 7.8701e-02, -1.3609e-01, 1.0381e-01, -3.143e-02, 0.0),
    3: (-35.65, -1.4252e-01, 3.9021e-01, -6.376e-01, 6.431e-01, -3.5624e-01, 7.9618e-02, 0.0),
    4: (-29.107, -2.0799e-01, 5.458e-01, -8.8843e-01, 9.1802e-01, -5.312e-01, 1.2834e-01, 0.0),
    5: (-19.144, 3.2173e-02, 1.3613e-01, -3.5657e-01, 5.1834e-01, -3.7722e-01, 1.1452e-01, 0.0),
    6: (-1.0, -3.9572e-02, 9.8033e-02, -3.1038e-01, 5.6657e-01, -5.8499e-01, 3.1634e-01, -6.7081e-02),
    7: (5.0, -1.3291e-02, -2.0812e-02, 9.0178e-02, -2.0033e-01, 2.1056e-01, -1.1e-01, 2.3616e-02),
    8: (1.0, -5.5852e-02, 3.3811e-02, 5.0639e-04, -4.5273e-02, 3.3213e-02, -9.09e-03, 0.0),
    9: (-7.8321, -3.7519e-02, -3.3422e-02, 4.645e-02, -2.7762e-02, 8.0206e-03, -9.064e-04, 0.0),
    10: (-60.163, 1.1598e-01, -1.6994e-01, 9.5228e-02, -3.2367e-02, 5.7516e-03, -3.9307e-04, 0.0),
    11: (-90.0, 7.0629e-02, -7.9439e-02, 3.2511e-02, -7.7746e-03, 9.8805e-04, -5.0408e-05, 0.0),
    12: (-1.492, -1.9411e-01, 6.2555e-02, -1.2703e-02, 2.0563e-03, -2.4608e-04, 1.7567e-05, -5.3628e-07),
    13: (-2.8741, -1.0861e-01, 3.6384e-02, -9.633e-03, 1.7331e-03, -1.9112e-04, 1.156e-05, -2.9157e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-4")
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
