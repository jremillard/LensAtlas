"""US10295785B2/embodiment-6: miniature camera lens, 7 elements, 8.259 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.259 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.6099, None),  # 1: stop
    (8.91317, 0.782196, (1.565, 58)),
    (174.9729, 0.05, None),
    (3.99673, 0.302029, (1.565, 58)),
    (3.73617, 1.280292, None),  # 5
    (13.30699, 0.344212, (1.661, 20.4)),
    (7.0013, 0.213144, None),
    (15.96323, 3.580727, (1.565, 58)),
    (-3.02418, 0.126363, None),
    (-1.67484, 0.392668, (1.583, 30.2)),  # 10
    (-9.47976, 0.190583, None),
    (2.33605, 1.413813, (1.607, 26.6)),
    (11.80476, 2.68774, None),
    (-7.75524, 1.007321, (1.661, 20.4)),
    (13.31519, 0.6, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.124713, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.68132e-03, -1.18952e-04, 1.13362e-05, -1.2437e-07),
    3: (0.0, 7.29332e-04, 1.51141e-06, -8.90408e-08, 6.38531e-08),
    4: (0.0, -1.03845e-02, 1.46163e-04, 2.86279e-06, -1.51391e-06),
    5: (0.0, -1.08021e-02, -7.31736e-05, 1.80317e-05, -3.09578e-06),
    6: (0.0, -6.35038e-03, -2.275e-04, -1.22835e-06, -9.05325e-07),
    7: (0.0, -5.5812e-03, 4.3552e-05, -1.39864e-06, -6.79016e-08),
    8: (0.0, -1.63416e-03, 8.56437e-05, -1.01809e-05, -7.33584e-08),
    9: (-5.180968, -1.38324e-03, -1.18127e-04, 1.03416e-05, -3.34786e-07),
    10: (-6.859986, 9.37551e-04, 4.52929e-05, -1.94722e-06, 4.45261e-08),
    11: (-2.927565, -7.27402e-04, 2.15537e-05, -1.10265e-06, 6.33913e-08),
    12: (-11.569375, 3.40542e-03, -2.76232e-04, 8.45204e-06, -2.71285e-07),
    13: (-1.696079, 1.0899e-03, -6.06066e-05, -4.44237e-06, 1.08531e-07),
    14: (-1.107181, -3.23765e-03, 5.46806e-05, 3.28949e-06, -8.0725e-08),
    15: (-4.616654, -2.16274e-03, 3.14064e-05, -7.54622e-08, -2.63984e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295785B2/embodiment-6")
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
