"""US11598935B2/embodiment-4: wide-angle lens, 9 elements, 4.03 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.03 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.673, 0.456, (1.562, 44.6)),  # 1
    (-2.647, 0.03, None),
    (2.17, 0.419, (1.634, 23.8)),
    (2.293, 0.355, None),
    (INF, -0.098, None),  # 5: stop
    (3.884, 0.25, (1.642, 22.5)),
    (3.442, 0.156, None),
    (10.726, 0.863, (1.544, 56)),
    (-2.575, -0.365, None),
    (INF, 0.441, None),  # 10
    (113.394, 0.25, (1.686, 18.4)),
    (-9.468, 0.05, None),
    (-9.362, 0.254, (1.686, 18.4)),
    (8.284, 0.69, None),
    (-3.054, 0.406, (1.686, 18.4)),  # 15
    (-5.949, 0.071, None),
    (-4.032, 0.899, (1.562, 44.6)),
    (-0.916, 0.035, None),
    (3.864, 0.55, (1.562, 44.6)),
    (0.893, 1.0, None),  # 20
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-15.262, 2.4243e-02, 1.0538e-02, -1.0716e-02, 5.9375e-03, -2.1478e-03, 5.1004e-04, -7.583e-05, 6.3753e-06, -2.2895e-07),
    2: (-17.458, 5.8421e-02, -3.0916e-03, 1.4112e-03, -4.4704e-03, 6.9032e-03, -4.9043e-03, 1.8516e-03, -3.5885e-04, 2.7772e-05),
    3: (0.5142, -5.3272e-02, 4.8269e-02, -5.6675e-02, 4.3824e-02, -2.1359e-02, 3.9595e-03, 0.0, 0.0, 0.0),
    4: (-10.082, -4.5324e-02, 1.4926e-01, -2.3332e-01, 1.7267e-01, 9.9994e-02, -3.8254e-01, 3.9099e-01, -1.8845e-01, 3.6761e-02),
    6: (0.0, 1.7321e-02, -6.9373e-03, -5.5179e-02, 4.8164e-02, -1.4656e-02, -3.4852e-04, 0.0, 0.0, 0.0),
    7: (0.0, 5.0473e-02, -2.4272e-02, -4.9145e-02, 6.2282e-02, -3.1563e-02, 6.6054e-03, 0.0, 0.0, 0.0),
    8: (0.0, 2.2878e-02, 4.3132e-03, -2.7927e-02, 2.8245e-02, -1.6589e-02, 4.1797e-03, 0.0, 0.0, 0.0),
    9: (-6.6561, -2.1926e-01, 2.7541e-01, -2.8729e-01, 1.6977e-01, -4.9548e-02, 2.1993e-03, 1.2389e-03, 0.0, 0.0),
    11: (-71.421, -1.2324e-01, 6.8711e-02, -1.363e-02, -4.711e-02, 2.7902e-02, -2.845e-03, -4.8403e-04, 0.0, 0.0),
    12: (20.528, 1.6218e-01, -4.041e-01, 4.6529e-01, -3.5028e-01, 1.6307e-01, -4.0724e-02, 4.1132e-03, 0.0, 0.0),
    13: (17.211, 6.943e-02, -2.1731e-01, 1.5993e-01, -3.9391e-02, -1.5876e-03, 2.2198e-03, -2.6906e-04, 0.0, 0.0),
    14: (14.837, -8.6871e-02, 5.6103e-02, -8.1108e-02, 9.2758e-02, -6.558e-02, 2.8994e-02, -8.0707e-03, 1.3168e-03, -9.5139e-05),
    15: (-4.4531, -6.5647e-02, 4.3001e-02, -5.6675e-02, 6.0038e-02, -3.8058e-02, 1.3593e-02, -2.5779e-03, 2.0471e-04, 0.0),
    16: (0.0, -1.1504e-01, 1.1606e-01, -8.9074e-02, 3.7175e-02, -6.4008e-03, -9.6408e-04, 6.8881e-04, -1.2376e-04, 7.7417e-06),
    17: (0.51256, -1.3219e-01, 1.5701e-01, -1.1289e-01, 4.8131e-02, -1.0864e-02, 9.2773e-04, 7.9797e-05, -2.0894e-05, 1.1029e-06),
    18: (-4.1044, -1.4033e-01, 1.1233e-01, -7.4399e-02, 3.7382e-02, -1.1736e-02, 2.2347e-03, -2.5294e-04, 1.5693e-05, -4.1074e-07),
    19: (-1.7019, -5.9629e-02, 1.8296e-02, -4.3993e-03, 7.0528e-04, -7.1891e-05, 4.6383e-06, -1.8434e-07, 4.1331e-09, -4.0118e-11),
    20: (-5.008, -2.6691e-02, 7.3713e-03, -1.5758e-03, 2.3178e-04, -2.3467e-05, 1.5823e-06, -6.7036e-08, 1.6039e-09, -1.6461e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17, 9: 19}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11598935B2/embodiment-4")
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
