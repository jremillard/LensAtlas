"""US11125978B2/embodiment-5: wide-angle lens, 7 elements, 5.47 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.47 / 1.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.454, 0.379, (1.545, 56.1)),  # 1
    (-7.76, 0.03, None),
    (2.723, 0.714, (1.544, 55.9)),
    (5.29, 0.243, None),
    (INF, 0.338, None),  # 5: stop
    (-306.955, 0.708, (1.544, 55.9)),
    (-5.404, -0.445, None),
    (INF, 0.562, None),
    (-5.609, 0.43, (1.669, 19.4)),
    (-11.394, 0.626, None),  # 10
    (-7.357, 0.532, (1.569, 38.5)),
    (13.413, 0.075, None),
    (2.348, 0.778, (1.544, 55.9)),
    (-33.63, 1.142, None),
    (8.589, 0.65, (1.534, 55.9)),  # 15
    (2.035, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-56.241, 1.4679e-03, 1.7145e-03, -3.9613e-04, 4.9301e-05, -2.0201e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-42.666, 4.6718e-03, 1.4068e-03, -4.0457e-04, 5.777e-05, -9.8779e-07, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0123, -2.6237e-03, 3.4813e-03, -1.2956e-03, 6.4402e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (1.3909, -1.2487e-02, 2.6265e-03, -2.5288e-03, 4.653e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.2264e-02, -1.84e-03, -2.7054e-03, 2.684e-03, -1.4531e-03, 2.6292e-04, 0.0, 0.0, 0.0),
    7: (0.33599, -2.9879e-02, -1.1611e-02, 1.109e-02, -4.3148e-03, 4.2582e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.1751e-02, -9.0398e-03, 1.4305e-03, 6.5961e-03, -5.2403e-03, 1.3566e-03, -1.0999e-04, 0.0, 0.0),
    10: (0.0, -3.1265e-03, -1.146e-02, 7.6802e-03, -3.5478e-03, 9.979e-04, -1.7845e-04, 1.6885e-05, 0.0, 0.0),
    11: (-4.6333, 6.055e-03, 1.1649e-03, -3.1736e-03, 1.3039e-03, -2.1913e-04, 8.0111e-07, 3.9094e-06, -3.1833e-07, 0.0),
    12: (0.0, -9.7259e-02, 3.8504e-02, -1.1587e-02, 2.4582e-03, -3.0601e-04, 1.9518e-05, -4.586e-07, -3.1116e-09, 0.0),
    13: (-6.351, 8.6976e-04, 2.7506e-03, -3.2007e-03, 9.7859e-04, -1.6391e-04, 1.6529e-05, -9.8749e-07, 3.208e-08, -4.3626e-10),
    14: (-85.06, 7.8388e-02, -2.9372e-02, 5.9427e-03, -7.9493e-04, 7.2587e-05, -4.4533e-06, 1.7471e-07, -3.9573e-09, 3.9506e-11),
    15: (0.19375, -5.501e-02, 4.0943e-03, 7.227e-04, -1.6344e-04, 1.4326e-05, -6.9605e-07, 1.9627e-08, -3.0046e-10, 1.9261e-12),
    16: (-0.97618, -7.197e-02, 1.4814e-02, -2.382e-03, 2.6378e-04, -1.9345e-05, 9.1384e-07, -2.6583e-08, 4.3212e-10, -3.0008e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11125978B2/embodiment-5")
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
