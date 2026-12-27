"""US8736977B2/embodiment-2: miniature camera lens, 5 elements, 6.02 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.02 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.019, None),  # 1: stop
    (4.0251, 0.687, (1.544, 55.9)),
    (-9.4732, 0.176, None),
    (-15.9296, 0.399, (1.64, 23.3)),
    (-34.7848, 1.217, None),  # 5
    (-1.40686, 0.37, (1.64, 23.3)),
    (-2.63794, 0.071, None),
    (-4.5546, 1.416, (1.544, 55.9)),
    (-1.80099, 0.03, None),
    (2.47356, 0.887, (1.544, 55.9)),  # 10
    (1.73048, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.7, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.998, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.20292, 3.33698e-04, -8.93721e-03, 1.09901e-03, -2.94827e-03, 0.0, 0.0, 0.0),
    3: (4.43229, -2.23322e-02, -8.80419e-03, -4.0283e-03, 6.40978e-04, 0.0, 0.0, 0.0),
    4: (1.0, -2.26009e-02, -1.115e-02, -2.37146e-03, 0.0, 0.0, 0.0, 0.0),
    5: (-83.2127, -2.97953e-02, -1.05333e-02, -2.06861e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-0.367259, -4.37862e-02, 1.97694e-02, -9.59722e-05, 2.10464e-03, 0.0, 0.0, 0.0),
    7: (0.441088, -3.13049e-03, 7.79546e-03, 1.22716e-03, -3.54441e-05, 0.0, 0.0, 0.0),
    8: (0.375275, 5.03488e-02, -2.7885e-02, 1.043e-02, -2.49331e-03, 2.46238e-04, 0.0, 0.0),
    9: (-0.551643, 2.42084e-02, -1.21665e-03, 5.54341e-04, -3.28727e-04, 1.31142e-04, -2.93999e-05, 2.48451e-06),
    10: (-1.2227, -4.2323e-02, 6.93989e-03, -8.92379e-04, 6.63187e-05, -4.1293e-06, 1.57321e-07, 0.0),
    11: (-4.09418, -2.32675e-02, 3.49132e-03, -4.28766e-04, 2.19738e-05, -1.66651e-07, -2.46886e-08, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8736977B2/embodiment-2")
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
