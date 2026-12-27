"""US10429611B2/embodiment-10: miniature camera lens, 7 elements, 4.29 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.29 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.475, None),  # 1: stop
    (1.824, 0.451, (1.545, 56.1)),
    (2.573, 0.168, None),
    (2.293, 0.22, (1.669, 19.5)),
    (1.523, 0.423, None),  # 5
    (INF, -0.379, None),
    (1.837, 0.616, (1.544, 56)),
    (11.181, 0.353, None),
    (8.386, 0.26, (1.669, 19.5)),
    (6.841, 0.362, None),  # 10
    (-4.437, 0.409, (1.566, 37.4)),
    (-5.137, 0.034, None),
    (1.597, 0.32, (1.544, 56)),
    (2.501, 0.543, None),
    (2.793, 0.358, (1.534, 55.9)),  # 15
    (1.298, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.4064, 2.1261e-02, 1.5313e-02, -4.6482e-02, 6.1031e-02, -4.8077e-02, 1.7331e-02, -2.2767e-03, 0.0, 0.0),
    3: (-2.8057, 1.3505e-02, -2.8525e-02, 5.189e-02, -1.1639e-01, 9.3751e-02, -3.0689e-02, 3.4517e-03, 0.0, 0.0),
    4: (-0.39444, -1.0107e-01, 1.151e-01, -1.722e-01, 1.0804e-01, -1.3222e-02, -5.5055e-03, 7.175e-04, 0.0, 0.0),
    5: (-2.7868, -1.3494e-01, 3.6646e-01, -6.5311e-01, 6.0292e-01, -2.7724e-01, 6.7113e-02, -8.7214e-03, 0.0, 0.0),
    7: (-0.65299, -1.2747e-01, 2.9698e-01, -4.8858e-01, 4.0983e-01, -1.5743e-01, 2.0962e-02, 1.1331e-03, 0.0, 0.0),
    8: (64.087, -3.2201e-02, -1.8251e-02, 7.443e-02, -1.3386e-01, 1.2361e-01, -6.0982e-02, 1.3278e-02, 0.0, 0.0),
    9: (-9.3487, -1.2385e-01, -2.0215e-02, -5.6287e-02, 1.1874e-01, -1.1589e-01, 7.1342e-02, -1.8883e-02, 0.0, 0.0),
    10: (-78.66, -3.7462e-02, -1.1628e-01, 1.6409e-01, -2.1274e-01, 1.7578e-01, -7.0206e-02, 1.0666e-02, 0.0, 0.0),
    11: (-66.635, 1.828e-02, -3.5546e-02, 5.8208e-02, -9.2558e-02, 4.7657e-02, -6.0292e-03, -9.367e-04, 0.0, 0.0),
    12: (5.0822, -1.557e-01, 1.4483e-01, -4.7857e-02, -2.2887e-02, 1.7294e-02, -2.6651e-03, 0.0, 0.0, 0.0),
    13: (-4.4795, -3.2373e-02, -3.2019e-02, -6.2514e-02, 1.3786e-01, -1.4618e-01, 9.1286e-02, -3.376e-02, 6.7504e-03, -5.5433e-04),
    14: (-1.838, 1.1314e-01, -2.514e-01, 1.9228e-01, -9.4871e-02, 3.1218e-02, -6.6519e-03, 8.4662e-04, -5.4055e-05, 1.056e-06),
    15: (-30.961, -3.0915e-01, 2.0558e-01, -1.0557e-01, 4.2965e-02, -1.1721e-02, 1.9182e-03, -1.6892e-04, 6.1463e-06, 0.0),
    16: (-7.7477, -1.7497e-01, 1.018e-01, -4.704e-02, 1.5246e-02, -3.4036e-03, 5.3215e-04, -5.6529e-05, 3.5955e-06, -1.0013e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10429611B2/embodiment-10")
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
