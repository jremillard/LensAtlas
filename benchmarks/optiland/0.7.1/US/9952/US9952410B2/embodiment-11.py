"""US9952410B2/embodiment-11: miniature camera lens, 6 elements, 1.25 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.25 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.3, 0.8, (1.535, 55.8)),  # 1
    (1.279, 2.205, None),
    (-2.503, 1.456, (1.639, 23.3)),
    (-3.672, 0.475, None),
    (1.861, 0.618, (1.544, 55.9)),  # 5
    (-3.418, -0.123, None),
    (INF, 0.677, None),  # 7: stop
    (-4.129, 0.665, (1.544, 55.9)),
    (-0.817, 0.062, None),
    (-1.265, 0.526, (1.66, 20.4)),  # 10
    (3.128, 0.05, None),
    (7.476, 0.885, (1.544, 55.9)),
    (-3.227, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.387, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.3954, 2.8165e-03, -6.1054e-04, 4.2208e-05, -1.2393e-06, 0.0, 0.0),
    2: (-0.41202, 6.4884e-03, 1.4619e-03, 2.5215e-03, -1.0302e-03, 0.0, 0.0),
    3: (-0.34677, -4.4579e-03, -1.0017e-02, 2.2353e-02, -8.1112e-03, 8.9159e-04, 0.0),
    4: (6.2312, 3.7513e-03, 2.8235e-04, 5.0608e-02, -3.4805e-02, 9.2632e-03, 0.0),
    5: (-9.1867, 9.2979e-02, -2.7234e-02, -2.8881e-01, 5.4739e-01, -3.8331e-01, 0.0),
    6: (-62.785, -1.5916e-01, 1.6068e-01, -1.9548e-01, 1.0185e-01, -6.5929e-02, 0.0),
    8: (-90.0, 3.128e-03, 2.9858e-01, -1.1022e+00, 1.3963e+00, -6.8491e-01, 0.0),
    9: (-1.7714, 8.5492e-01, -1.7621e+00, 1.6576e+00, -6.8775e-01, 5.3425e-02, 0.0),
    10: (-0.4535, 5.3625e-01, -1.3097e+00, 1.5328e+00, -7.6877e-01, 1.2058e-01, 0.0),
    11: (-70.684, 9.5546e-02, -1.0911e-01, 6.3375e-02, 4.6055e-03, -8.8703e-03, 0.0),
    12: (-38.485, 3.3434e-01, -4.0973e-01, 3.1421e-01, -1.4337e-01, 3.6917e-02, -4.1764e-03),
    13: (-0.51585, 1.6687e-01, -1.2832e-01, 1.3211e-01, -8.6719e-02, 3.0722e-02, -4.393e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9952410B2/embodiment-11")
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
