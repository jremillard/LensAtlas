"""US12782690B2/table-17: miniature camera lens, 7 elements, 1.689 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.689 / 1.43

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -4.44, None),  # 1: stop
    (8.161, 0.684, (1.661, 20.53)),
    (2.858, 0.748, None),
    (0.99, 0.489, (1.5346, 55.69)),
    (0.616, 0.964, None),  # 5
    (3.954, 0.908, (1.6613, 20.37)),
    (7.38, 0.875, None),
    (-20.138, 1.302, (1.5928, 68.35)),
    (-1.984, 0.05, None),
    (3.876, 1.756, (1.5444, 55.82)),  # 10
    (-3.502, 0.03, None),
    (-3.898, 0.506, (1.661, 20.53)),
    (2.754, 0.351, None),
    (1.678, 1.337, (1.5444, 55.82)),
    (-9.927, 0.337, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    4: (-0.90236, -4.8356e-02, 8.8355e-03, -8.2786e-02, 7.0825e-02, -3.3328e-02, 1.1412e-02, -3.0959e-03, 6.3968e-04, -9.1477e-05, 7.927e-06, -2.9918e-07, -5.7734e-09, 6.2472e-10, 2.1842e-13),
    5: (-4.4021, 1.5101e+00, -4.5369e+00, 1.2392e+01, -2.7171e+01, 4.4493e+01, -5.3657e+01, 4.7652e+01, -3.115e+01, 1.4888e+01, -5.116e+00, 1.2239e+00, -1.9207e-01, 1.7591e-02, -7.0091e-04),
    6: (4.9585, 3.0159e-02, 3.0854e-01, -1.7882e+00, 7.1284e+00, -1.9368e+01, 3.7201e+01, -5.1528e+01, 5.1914e+01, -3.7998e+01, 1.996e+01, -7.3191e+00, 1.776e+00, -2.5587e-01, 1.6545e-02),
    7: (42.309, 7.2762e-02, -9.7795e-02, 5.353e-01, -7.9249e-01, -2.0353e+00, 1.2641e+01, -2.832e+01, 3.5379e+01, -2.5906e+01, 1.0404e+01, -1.7721e+00, 4.0114e-04, 3.493e-04, 8.2516e-05),
    10: (-2.8565, 5.273e-03, -5.0797e-03, 4.4535e-03, -2.4717e-03, 7.7976e-04, -9.2075e-05, -1.7138e-05, 6.0471e-06, -4.7476e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-80.101, -1.8431e-01, 1.1765e-02, 1.218e-01, -1.087e-01, 4.6789e-02, -1.1543e-02, 1.6396e-03, -1.2204e-04, 3.5518e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-57.855, -2.0331e-01, 6.3561e-02, 7.5849e-02, -8.5389e-02, 3.9654e-02, -1.0342e-02, 1.5658e-03, -1.2741e-04, 4.2516e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-22.855, -8.1076e-02, 9.346e-02, -6.3756e-02, 3.0853e-02, -1.0356e-02, 2.2913e-03, -3.1575e-04, 2.4472e-05, -8.1169e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-5.3912, -4.1207e-03, 1.3107e-02, -1.0014e-02, 4.1362e-03, -1.0779e-03, 1.8734e-04, -2.1489e-05, 1.454e-06, -4.2535e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-35.545, 3.3671e-02, -1.1055e-02, 7.3478e-03, -4.7958e-03, 1.7243e-03, -3.4265e-04, 3.7944e-05, -2.1963e-06, 5.2483e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12782690B2/table-17")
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
