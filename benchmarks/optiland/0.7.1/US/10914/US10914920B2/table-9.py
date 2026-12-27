"""US10914920B2/table-9: miniature camera lens, 7 elements, 4.157 mm, f/1.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.157 / 1.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.232, None),  # 1: stop
    (2.528, 0.595, (1.5462, 55.95)),
    (39.804, 0.039, None),
    (2.277, 0.243, (1.658, 21.49)),
    (1.612, 0.606, None),  # 5
    (-8.74, 0.221, (2, 21.5)),
    (-9.477, 0.138, None),
    (12.112, 0.61, (1.5462, 55.95)),
    (9.02, 0.198, None),
    (20.412, 0.502, (1.5462, 55.95)),  # 10
    (-1.523, 0.649, None),
    (-4.238, 0.252, (1.6417, 23.97)),
    (-37.483, 0.373, None),
    (-3.064, 0.286, (1.5462, 55.95)),
    (9.061, 0.5, None),  # 15
    (INF, 0.21, (1.5187, 64.17)),
    (INF, 0.178, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.38514, 1.6752e-02, -1.3794e-02, 3.8728e-02, -4.2829e-02, 2.2903e-02, -2.477e-03, -1.0936e-03),
    3: (99.006, -1.3158e-02, 4.4524e-02, -3.2026e-02, -4.8542e-03, 7.8022e-03, 1.0275e-02, -7.9867e-03),
    4: (-6.6276, -7.4407e-02, -5.0585e-03, 5.3682e-02, -7.3883e-02, 2.0058e-03, 5.8889e-02, -3.0282e-02),
    5: (-4.6881, -1.4354e-02, -5.7898e-02, 7.9738e-02, -5.7887e-02, 4.1464e-03, 2.351e-02, -3.6852e-03),
    6: (-17.329, -3.4337e-02, -3.6924e-02, -4.1227e-02, 9.9216e-03, 1.4438e-02, -5.7469e-03, 2.696e-03),
    7: (10.158, -8.4726e-03, -4.5837e-02, -3.4739e-03, 4.5538e-03, 2.3901e-03, 1.5152e-03, -1.8285e-03),
    8: (57.773, -3.3619e-02, 2.3249e-02, 2.273e-03, -3.4739e-03, -2.882e-04, 9.3361e-04, -2.2105e-04),
    9: (-42.617, -8.3554e-02, -2.2152e-03, 5.3402e-05, -4.5348e-04, 3.0375e-04, 4.6695e-04, -5.6533e-06),
    10: (-99.001, -5.0227e-02, -8.9263e-03, -1.7376e-03, -1.3588e-03, 3.1612e-04, 1.6503e-04, 7.0158e-05),
    11: (-3.4682, -4.3778e-02, 1.8485e-02, -1.9649e-04, -3.4735e-06, 7.2696e-05, 2.1754e-05, -1.8098e-05),
    12: (-17.43, -1.1851e-02, -1.6618e-03, 2.3643e-04, 2.0728e-05, -2.2386e-05, 5.1462e-07, 7.4375e-08),
    13: (99.003, -1.4655e-02, 9.0132e-05, 7.907e-05, 9.668e-06, -3.5653e-07, -6.5423e-08, 2.215e-09),
    14: (0.4224, -6.344e-04, 3.072e-03, 1.2326e-04, -5.9641e-06, -6.7124e-07, -1.9676e-09, 2.54e-08),
    15: (1.4836, -2.4815e-02, 3.9627e-03, -5.1046e-04, 2.1289e-05, 1.1792e-06, 2.4512e-08, -1.5888e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10914920B2/table-9")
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
