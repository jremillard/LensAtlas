"""US10908393B2/embodiment-5: wide-angle lens, 7 elements, 3.06 mm, f/1.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.06 / 1.93

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.818, 0.2, (1.544, 56)),  # 1
    (11.397, 0.325, None),
    (1.559, 0.231, (1.559, 40.4)),
    (1.626, 0.442, None),
    (INF, -0.26, None),  # 5: stop
    (1.634, 0.568, (1.544, 56)),
    (-4.34, 0.219, None),
    (8.925, 0.2, (1.688, 18.7)),
    (2.877, 0.106, None),
    (3.651, 0.257, (1.544, 55.9)),  # 10
    (4.471, 0.372, None),
    (8.057, 0.592, (1.544, 56)),
    (-1.588, 0.482, None),
    (-22.412, 0.25, (1.543, 54.1)),
    (1.257, 0.5, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-68.681, 1.2862e-01, -8.5759e-02, -9.001e-03, 7.2104e-02, -6.6657e-02, 3.086e-02, -7.5155e-03, 8.0322e-04, -1.2514e-05),
    2: (74.045, 3.0059e-01, -4.2483e-01, 8.2064e-01, -1.6327e+00, 2.3406e+00, -2.1698e+00, 1.2166e+00, -3.7435e-01, 4.8554e-02),
    3: (-11.357, 1.7127e-01, -5.2414e-01, 1.247e-01, 1.2955e+00, -3.7282e+00, 5.0467e+00, -3.6316e+00, 1.3445e+00, -2.0327e-01),
    4: (-16.729, 2.4618e-01, -1.314e+00, 3.169e+00, -6.6213e+00, 1.009e+01, -1.0008e+01, 6.1458e+00, -2.119e+00, 3.1072e-01),
    6: (-3.1958, 6.3216e-02, -4.3647e-02, -9.4229e-03, 1.1513e-02, 5.4376e-02, 3.7503e-02, -3.0637e-02, -6.7882e-02, 3.6305e-02),
    7: (-11.996, 2.8878e-02, -9.2554e-02, 6.3422e-02, -1.5137e-02, -1.6485e-02, 2.195e-02, 3.268e-02, 1.8564e-02, -6.0022e-02),
    8: (-90.0, 8.2529e-02, -4.3178e-01, 4.9482e-01, -2.8897e-01, 6.2298e-02, 7.465e-02, 2.2762e-02, -1.092e-02, -1.0845e-01),
    9: (1.953, 6.3938e-02, -3.9563e-01, 1.5056e+00, -5.9975e+00, 1.5952e+01, -2.5903e+01, 2.5085e+01, -1.3254e+01, 2.9037e+00),
    10: (-29.442, -1.3415e-01, 8.9091e-01, -4.3437e+00, 1.6025e+01, -3.8508e+01, 5.829e+01, -5.3847e+01, 2.7792e+01, -6.1571e+00),
    11: (-90.0, -6.6622e-02, -1.7301e-01, 1.4324e+00, -5.013e+00, 1.088e+01, -1.4565e+01, 1.163e+01, -5.0692e+00, 9.2562e-01),
    12: (-22.622, 3.4111e-02, -2.8689e-01, 1.1812e+00, -3.1612e+00, 5.2218e+00, -5.3725e+00, 3.3392e+00, -1.1456e+00, 1.6579e-01),
    13: (-1.9292, 1.2596e-01, -5.6882e-02, -1.0559e-01, 3.6041e-01, -4.7335e-01, 3.3575e-01, -1.3334e-01, 2.7311e-02, -2.193e-03),
    14: (89.999, -3.5299e-01, 3.7635e-01, -2.9849e-01, 1.7315e-01, -6.3174e-02, 1.3703e-02, -1.6862e-03, 1.052e-04, -2.3888e-06),
    15: (-7.714, -1.983e-01, 1.8759e-01, -1.3784e-01, 7.1271e-02, -2.5305e-02, 5.9463e-03, -8.6788e-04, 7.0201e-05, -2.3807e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10908393B2/embodiment-5")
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
