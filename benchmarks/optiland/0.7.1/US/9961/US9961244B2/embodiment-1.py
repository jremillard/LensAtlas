"""US9961244B2/embodiment-1: miniature camera lens, 7 elements, 5.68 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 5.68 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.181, 1.0, (1.544, 55.9)),  # 1
    (4.252, 3.238, None),
    (-5.92, 3.159, (1.614, 25.6)),
    (-7.284, 0.1, None),
    (4.626, 2.82, (1.544, 55.9)),  # 5
    (-13.179, -0.167, None),
    (INF, 1.602, None),  # 7: stop
    (98.781, 0.906, (1.633, 23.4)),
    (2.763, 0.149, None),
    (4.151, 3.338, (1.544, 55.9)),  # 10
    (-5.431, 1.026, None),
    (14.226, 0.648, (1.583, 30.2)),
    (8.412, 0.099, None),
    (2.486, 0.8, (1.544, 55.9)),
    (2.166, 1.0, None),  # 15
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.514, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (3.1807, -1.1925e-04, 1.8817e-06, -1.1255e-06, 6.253e-08, 0.0, 0.0),
    2: (0.34043, -1.1956e-03, -4.9516e-05, -8.9391e-06, 8.4241e-08, 0.0, 0.0),
    3: (1.9882, -2.4128e-04, 2.5768e-05, -2.0904e-06, 1.8724e-06, 0.0, 0.0),
    4: (-0.389, 9.008e-05, 4.5084e-05, 3.8405e-07, 3.7898e-07, 0.0, 0.0),
    5: (-0.53114, 3.252e-04, -3.1269e-06, 4.0507e-06, -9.959e-07, 0.0, 0.0),
    6: (3.5918, -2.2266e-03, 1.4038e-04, -2.3596e-05, 1.2905e-06, 0.0, 0.0),
    8: (-90.0, -2.1035e-02, 2.8761e-03, -3.7269e-04, 1.948e-05, 0.0, 0.0),
    9: (-4.1064, -4.1968e-03, 9.4233e-04, 4.0039e-06, -6.7336e-06, 0.0, 0.0),
    10: (-2.0075, -2.0423e-03, -1.2719e-04, 1.5599e-04, -1.482e-05, 0.0, 0.0),
    11: (-1.7158, -4.4866e-03, 4.6202e-04, -4.1116e-05, 1.7036e-06, 0.0, 0.0),
    12: (25.106, 8.2483e-03, -8.8326e-03, 1.7317e-03, -2.5251e-04, 2.2279e-05, -8.4111e-07),
    13: (6.5392, 5.6805e-03, -1.0348e-02, 2.3252e-03, -2.907e-04, 2.0122e-05, -6.0944e-07),
    14: (-2.3882, -2.5717e-02, 9.0312e-04, 7.6099e-04, -1.379e-04, 9.98e-06, -2.813e-07),
    15: (-0.87887, -4.6985e-02, 7.1837e-03, -7.7392e-04, 5.5476e-05, -2.5375e-06, 4.6489e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9961244B2/embodiment-1")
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
