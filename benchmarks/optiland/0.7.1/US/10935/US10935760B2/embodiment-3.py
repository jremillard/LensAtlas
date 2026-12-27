"""US10935760B2/embodiment-3: miniature camera lens, 7 elements, 4.45 mm, f/1.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.45 / 1.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.394, None),  # 1: stop
    (1.987, 0.694, (1.545, 56.1)),
    (121.677, 0.074, None),
    (-9.603, 0.3, (1.669, 19.5)),
    (30.41, 0.16, None),  # 5
    (7.159, 0.342, (1.534, 55.9)),
    (11.807, 0.149, None),
    (INF, 0.265, None),
    (-23.739, 0.298, (1.614, 26)),
    (13.808, 0.1, None),  # 10
    (4.283, 0.264, (1.669, 19.5)),
    (4.416, 0.249, None),
    (5.852, 1.174, (1.544, 56)),
    (-4.247, 0.561, None),
    (-59.169, 0.28, (1.534, 55.9)),  # 15
    (1.423, 0.35, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.153, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.80689, -3.2611e-04, 3.1289e-02, -6.3468e-02, 6.2396e-02, -3.2346e-02, 5.7937e-03, 0.0, 0.0, 0.0),
    3: (0.0000000088926, 1.2103e-02, -2.5074e-02, 1.1675e-03, 4.5233e-03, -1.6753e-03, 0.0, 0.0, 0.0, 0.0),
    4: (26.476, 5.2817e-02, -5.6781e-02, 4.5925e-02, -2.4093e-02, 1.3133e-02, -3.0099e-03, 0.0, 0.0, 0.0),
    5: (89.999, 3.3096e-02, -5.3845e-02, 3.8583e-02, -4.3627e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (2.8957, 1.0576e-03, -4.5101e-02, 2.554e-02, 4.4202e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, 1.8576e-02, -3.9872e-02, 3.7392e-02, -4.0806e-02, 2.9518e-02, -8.4668e-03, 0.0, 0.0, 0.0),
    9: (-90.0, -4.6969e-02, 3.1922e-02, -1.2871e-01, 1.3183e-01, -9.4387e-02, 2.5756e-02, 0.0, 0.0, 0.0),
    10: (-90.0, -1.9799e-01, 2.7702e-01, -3.8039e-01, 2.8466e-01, -1.2615e-01, 2.5765e-02, 0.0, 0.0, 0.0),
    11: (-90.0, -1.5263e-01, 6.8409e-02, -1.8072e-02, -8.5314e-03, 1.0108e-02, -2.6778e-03, 0.0, 0.0, 0.0),
    12: (-31.614, -8.6348e-02, -1.3552e-02, 4.8735e-02, -2.5181e-02, 5.2587e-03, -3.2915e-04, -2.1153e-05, 0.0, 0.0),
    13: (-12.782, 1.7446e-02, -4.8449e-02, 2.9337e-02, -9.0016e-03, 3.0948e-04, 4.7868e-04, -1.1548e-04, 1.0769e-05, -3.6886e-07),
    14: (-53.074, 5.9538e-03, -1.7938e-03, 3.6364e-03, -2.546e-03, 7.1554e-04, -9.0294e-05, 2.5272e-06, 4.4885e-07, -3.0101e-08),
    15: (90.0, -2.5331e-01, 1.7007e-01, -7.8029e-02, 2.4927e-02, -5.2066e-03, 6.8665e-04, -5.4929e-05, 2.433e-06, -4.5818e-08),
    16: (-11.726, -9.0783e-02, 5.0948e-02, -2.0349e-02, 5.7618e-03, -1.1852e-03, 1.6604e-04, -1.4443e-05, 6.9064e-07, -1.3774e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-3")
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
