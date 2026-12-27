"""US10502933B2/embodiment-4: miniature camera lens, 7 elements, 3.369 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.369 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.53465975, 1.732, (2.001, 29.13)),  # 1
    (7.895641835, 9.378, None),
    (-68.46506975, 1.463, (1.702, 41.15)),
    (8.190388033, 2.487, None),
    (27.54936977, 18.545, (2.002, 19.32)),  # 5
    (-66.13224074, 6.603, None),
    (INF, 0.2, None),  # 7: stop
    (20.68817509, 2.478, (1.497, 81.56)),
    (-10.83858406, 0.218, None),
    (8.984929816, 4.354, (1.497, 81.56)),  # 10
    (-19.13849739, 0.531, None),
    (41.4887939, 1.565, (2.002, 19.32)),
    (6.552024662, 1.421, None),
    (27.43112034, 6.412, (1.487, 70.44)),
    (-10.77055437, 0.611, None),  # 15
    (INF, 1.0, (1.517, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.415516, 5.005216e-06, 0.0, 0.0, 0.0),
    2: (-0.2043627, -2.497868e-05, 0.0, 0.0, 0.0),
    3: (0.0, 1.163338e-04, -1.135504e-06, 1.971134e-09, 2.648258e-11),
    4: (0.0, -1.029252e-04, -1.622858e-07, -7.896455e-08, 6.247517e-10),
    5: (0.0, -2.878851e-05, -1.941732e-07, 0.0, 0.0),
    6: (0.0, 2.259564e-05, -3.396594e-07, 0.0, 0.0),
    8: (0.0, 8.050329e-05, -4.92482e-06, 0.0, 0.0),
    9: (0.0, 2.544076e-04, -1.776479e-06, 0.0, 0.0),
    10: (0.0, -2.800232e-04, -3.721655e-06, 0.0, 0.0),
    11: (0.0, -2.016346e-04, 3.581189e-07, 0.0, 0.0),
    12: (0.0, -1.080235e-04, 1.665651e-06, 0.0, 0.0),
    13: (0.0, -2.343676e-04, 3.183615e-06, 0.0, 0.0),
    14: (0.0, -4.070383e-05, 2.258674e-05, -1.468302e-06, 3.93662e-08),
    15: (0.0, 9.879287e-04, -8.401761e-06, -1.215394e-07, -3.464589e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10502933B2/embodiment-4")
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
