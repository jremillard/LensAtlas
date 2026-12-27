"""US9588318B2/embodiment-6: miniature camera lens, 6 elements, 4.65 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.432, None),  # 1: stop
    (1.727, 0.603, (1.544, 55.9)),
    (7.524, 0.072, None),
    (4.109, 0.25, (1.639, 23.5)),
    (2.311, 0.294, None),  # 5
    (8.878, 0.522, (1.544, 55.9)),
    (-25.904, 0.498, None),
    (-17.457, 0.3, (1.639, 23.5)),
    (27.658, 0.188, None),
    (4.842, 0.569, (1.639, 23.5)),  # 10
    (4.857, 0.296, None),
    (2.63, 0.812, (1.544, 55.9)),
    (1.835, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.308, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.60874, -9.5049e-03, -2.1945e-02, 4.686e-02, -7.0167e-02, 4.8758e-02, -1.4041e-02, 0.0),
    3: (-37.106, -1.1616e-01, 2.5721e-01, -3.2569e-01, 2.6615e-01, -1.2115e-01, 2.1429e-02, 0.0),
    4: (-29.156, -1.7085e-01, 3.5295e-01, -4.2305e-01, 3.3683e-01, -1.5593e-01, 2.9114e-02, 0.0),
    5: (-19.144, 6.6138e-02, -6.053e-02, 1.8616e-01, -2.5251e-01, 1.7905e-01, -4.561e-02, 0.0),
    6: (-1.0, -5.0124e-02, 1.4389e-01, -5.0766e-01, 1e+00, -1.0939e+00, 6.2593e-01, -1.4105e-01),
    7: (5.0, -1.5456e-02, -5.8208e-02, 2.0659e-01, -4.2646e-01, 4.6221e-01, -2.5474e-01, 5.788e-02),
    8: (-5.9535, -3.6137e-02, 8.7364e-03, -3.1274e-02, 2.0951e-02, -5.8326e-03, -1.0402e-03, 0.0),
    9: (-7.8321, -1.0471e-02, -7.5853e-02, 6.786e-02, -3.0388e-02, 7.2835e-03, -7.2649e-04, 0.0),
    10: (-59.144, 8.5717e-02, -1.4858e-01, 9.1199e-02, -3.5229e-02, 7.3442e-03, -6.0576e-04, 0.0),
    11: (-83.644, 2.2625e-02, -4.1223e-02, 1.7061e-02, -4.2401e-03, 5.6556e-04, -3.0575e-05, 0.0),
    12: (-1.7136, -2.1031e-01, 6.5758e-02, -1.16e-02, 1.5079e-03, -1.5284e-04, 1.0179e-05, -3.0677e-07),
    13: (-2.8741, -1.1931e-01, 4.1872e-02, -1.1217e-02, 1.9721e-03, -2.0875e-04, 1.2091e-05, -2.9398e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9588318B2/embodiment-6")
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
