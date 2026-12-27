"""US11262545B2/embodiment-6: telephoto lens, 6 elements, 15.16 mm, f/3.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 15.16 / 3.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.597, 2.1, (1.544, 56)),  # 1
    (-86.874, 0.1, None),
    (8.206, 0.392, (1.583, 30.2)),
    (2.397, 0.418, None),
    (INF, -0.356, None),  # 5: stop
    (3.756, 0.903, (1.544, 56)),
    (-18.042, 0.291, None),
    (-4.501, 1.407, (1.699, 30.1)),
    (9.697, 0.159, None),
    (-20.637, 0.479, (1.705, 14)),  # 10
    (-7.1, 0.28, None),
    (4.068, 0.433, (1.584, 28.2)),
    (3.961, 0.64, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 6.478, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.65414, -1.4849e-05, -5.8894e-05, 4.5996e-05, -9.6495e-06, 9.6901e-07, 0.0, 0.0),
    2: (10.0, 1.6698e-02, -2.1221e-03, 1.0844e-03, -4.38e-04, 8.8476e-05, 0.0, 0.0),
    3: (15.761, -3.9489e-02, 1.8676e-02, -7.5885e-03, 1.7021e-03, -1.5341e-04, 0.0, 0.0),
    4: (0.8288, -6.6862e-02, 2.9584e-02, -1.2755e-02, 3.3849e-03, -5.3258e-04, 0.0, 0.0),
    6: (0.0, 8.1352e-03, 3.5096e-03, 9.7907e-07, 2.1214e-04, -1.3644e-04, 0.0, 0.0),
    7: (0.0, 4.3451e-03, -7.4659e-03, 3.0163e-03, -4.177e-04, -1.1639e-04, 0.0, 0.0),
    10: (-19.007, 4.5772e-02, -5.1548e-02, 4.0394e-02, -1.5774e-02, 2.6918e-03, -1.055e-04, 0.0),
    11: (-1.0, 4.1364e-02, -7.1129e-02, 6.3146e-02, -2.6426e-02, 4.6943e-03, -1.9522e-04, 0.0),
    12: (-25.201, -9.5493e-03, -8.2393e-02, 6.943e-02, -2.8339e-02, 4.3463e-03, -1.2912e-04, 3.1442e-05),
    13: (-10.855, -3.9328e-02, -1.7191e-02, 1.618e-02, -3.7919e-03, -1.8046e-03, 1.0659e-03, -1.4776e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11262545B2/embodiment-6")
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
