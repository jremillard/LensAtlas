"""US9435983B2/embodiment-2: miniature camera lens, 6 elements, 3.47 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.47 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.374, None),  # 1: stop
    (2.07, 0.685, (1.544, 55.9)),
    (-68.863, 0.07, None),
    (2.766, 0.22, (1.65, 21.4)),
    (1.626, 0.314, None),  # 5
    (5.802, 0.559, (1.544, 55.9)),
    (-7.584, 0.306, None),
    (-1.748, 0.236, (1.65, 21.4)),
    (-2.356, 0.052, None),
    (4.295, 1.044, (1.544, 55.9)),  # 10
    (-6.443, 0.269, None),
    (1.183, 0.268, (1.535, 55.7)),
    (0.71, 0.45, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.117, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.035005, 1.4791e-03, -1.8918e-02, 5.1192e-02, -6.759e-02, 4.5033e-02, -1.2495e-02, 0.0),
    3: (90.0, -1.0843e-01, 3.4609e-01, -4.8786e-01, 3.7995e-01, -1.6223e-01, 2.7741e-02, 0.0),
    4: (-39.254, -1.6103e-01, 4.1878e-01, -5.3253e-01, 3.6906e-01, -1.5065e-01, 2.8162e-02, 0.0),
    5: (-15.159, 8.7774e-02, -2.4368e-01, 5.1365e-01, -5.7649e-01, 3.0845e-01, -6.1447e-02, 5.9819e-07),
    6: (-43.861, -4.4301e-02, -2.9701e-02, 3.6391e-02, -3.7884e-02, 3.8097e-02, -1.0543e-02, 0.0),
    7: (17.941, -1.3329e-01, 1.3335e-01, -1.262e-01, -1.1038e-01, 3.1886e-01, -2.026e-01, 4.1293e-02),
    8: (-0.11722, -5.2943e-02, 2.5223e-01, -4.085e-01, 3.981e-01, -1.7521e-01, 2.762e-02, 1.6667e-06),
    9: (-6.6142, -1.4201e-01, 2.5904e-01, -3.0724e-01, 2.1911e-01, -7.9275e-02, 1.188e-02, -1.0252e-04),
    10: (1.3599, -5.4346e-02, 4.0917e-02, -7.3444e-02, 5.169e-02, -1.869e-02, 2.6405e-03, 0.0),
    11: (-86.708, -1.5355e-02, 1.8405e-02, -2.5171e-02, 1.0534e-02, -1.8652e-03, 1.1725e-04, 0.0),
    12: (-7.2246, -3.834e-01, 1.8322e-01, -5.8503e-02, 1.3756e-02, -2.2384e-03, 2.3262e-04, -1.1908e-05),
    13: (-3.5041, -2.3343e-01, 1.5952e-01, -7.5133e-02, 2.277e-02, -4.1841e-03, 4.1466e-04, -1.6812e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435983B2/embodiment-2")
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
