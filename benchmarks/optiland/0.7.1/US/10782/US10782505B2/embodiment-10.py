"""US10782505B2/embodiment-10: miniature camera lens, 6 elements, 8.03 mm, f/1.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.03 / 1.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.217, None),  # 1: stop
    (3.169, 2.16, (1.545, 56)),
    (45.693, 0.188, None),
    (8.228, 0.845, (1.545, 56)),
    (-36.758, 0.025, None),  # 5
    (115.379, 0.23, (1.688, 18.7)),
    (5.264, 0.8, None),
    (-5.245, 0.453, (1.544, 56)),
    (-5.179, 0.156, None),
    (-11.155, 1.937, (1.688, 18.7)),  # 10
    (-11.388, 0.224, None),
    (-49.637, 1.68, (1.544, 56)),
    (5.107, 0.386, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.285, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.33226, 3.3189e-04, 2.9693e-04, -1.3109e-04, 3.3812e-05, -4.3967e-06, 2.0982e-07, 0.0),
    3: (90.0, 3.09e-03, -1.9967e-03, 4.0856e-04, -1.5245e-05, -7.3732e-06, 1.0264e-06, 0.0),
    4: (-4.4249, 2.003e-03, -3.1375e-03, 1.0737e-04, 1.8556e-04, -4.189e-05, 3.7169e-06, 0.0),
    5: (89.524, 1.5642e-02, -2.0561e-02, 9.8677e-03, -2.4715e-03, 3.1306e-04, -1.5144e-05, 0.0),
    6: (-61.72, 2.257e-02, -1.1594e-02, 3.985e-03, -3.4516e-04, -8.9432e-05, 1.2678e-05, 0.0),
    7: (-33.431, 4.0116e-02, -9.3848e-03, 3.1615e-03, -7.2844e-04, 1.6595e-04, 0.0, 0.0),
    8: (3.3852, 2.2221e-03, 8.7451e-03, -6.002e-03, 1.8919e-03, -1.8817e-04, 1.6752e-05, 0.0),
    9: (6.1686, -1.7671e-03, 2.0013e-02, -1.6699e-02, 6.2696e-03, -1.1303e-03, 9.0933e-05, 0.0),
    10: (7.1825, -1.7538e-02, 1.0347e-02, -1.0916e-02, 4.0087e-03, -8.0245e-04, 6.3826e-05, 0.0),
    11: (-2.7193, -2.3003e-02, 1.2105e-02, -5.1202e-03, 1.1759e-03, -1.5754e-04, 1.1599e-05, -3.4148e-07),
    12: (-8.0953, -3.8915e-02, 1.9375e-02, -6.8476e-03, 1.4684e-03, -1.9241e-04, 1.4558e-05, -4.7839e-07),
    13: (-26.636, -2.6972e-03, -8.8776e-04, 4.8839e-04, -1.1693e-04, 1.5001e-05, -1.0124e-06, 2.8425e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782505B2/embodiment-10")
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
