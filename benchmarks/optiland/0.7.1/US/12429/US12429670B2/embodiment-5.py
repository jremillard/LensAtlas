"""US12429670B2/embodiment-5: wide-angle lens, 5 elements, 0.8 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.8 / 1.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.1168, 0.55, (1.616, 23.5)),  # 1
    (1.23, 0.35, None),
    (1.6019, 0.55, (1.553, 37.4)),
    (1.7802, 0.45, None),
    (INF, 0.039, None),  # 5: stop
    (11.0447, 0.845, (1.57, 28.3)),
    (-1.0964, 0.283, None),
    (4.0184, 0.579, (1.571, 60.6)),
    (2.8536, 0.19, None),
    (INF, 0.152, None),  # 10
    (0.9821, 0.514, (1.634, 20.3)),
    (9.8039, 0.345, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.294, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.381582, 1.0819607e-01, -4.8615831e-02, 1.3139241e-02, -2.3356971e-03, 2.9766482e-04, -2.5579122e-05, 1.223992e-06, -2.0302049e-08, 0.0),
    2: (-0.535333, -2.7959294e-01, 7.825931e-01, -1.4440482e+00, 1.8596919e+00, -1.8666311e+00, 1.2362531e+00, -4.5003984e-01, 6.7763059e-02, 0.0),
    3: (-0.941821, -4.4975078e-01, 2.0307793e+00, -5.297387e+00, 9.873954e+00, -1.1313503e+01, 6.7488126e+00, -1.5895904e+00, 0.0, 0.0),
    4: (2.5577, 3.1189633e-01, -1.4022562e+00, 1.2317367e+01, 4.6462389e+01, -7.7564252e+02, 3.5316767e+03, -7.2605636e+03, 5.7730511e+03, 0.0),
    6: (-79.284, 6.0163347e-02, -1.7902742e+00, 1.7205007e+01, -9.4811418e+01, 3.0497203e+02, -5.1566547e+02, 3.6252474e+02, 0.0, 0.0),
    7: (0.229689, 5.4318864e-02, 3.5044575e-01, -8.9401357e-01, 2.6242647e-02, 4.7713721e+00, -8.4837517e+00, 5.1949341e+00, 0.0, 0.0),
    8: (0.14929, -1.5803199e-01, 1.1820663e+00, -3.7551276e+00, 8.20103e+00, -1.1708575e+01, 1.0552312e+01, -5.4035635e+00, 1.2006126e+00, 0.0),
    9: (-91.7085, -4.4318744e-01, 8.1129181e-01, 3.1020376e-03, -6.7052467e+00, 2.6825221e+01, -5.4934552e+01, 6.4569778e+01, -4.1325657e+01, 1.1245109e+01),
    11: (-0.454156, -5.6676857e-01, 6.9105995e-01, -3.4435813e+00, 1.3476696e+01, -3.529392e+01, 5.6897877e+01, -5.4563822e+01, 2.8693354e+01, -6.423684e+00),
    12: (28.4076, 1.4963293e-01, -1.1186148e+00, 3.803436e+00, -8.8289886e+00, 1.3062776e+01, -1.2063674e+01, 6.7395032e+00, -2.0916978e+00, 2.7744539e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-5")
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
