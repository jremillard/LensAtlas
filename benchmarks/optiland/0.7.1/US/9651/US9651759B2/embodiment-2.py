"""US9651759B2/embodiment-2: miniature camera lens, 6 elements, 3.62 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.62 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.894, 0.5, (1.535, 55.7)),  # 1
    (-28.073, 0.184, None),
    (INF, 0.1, None),  # 3: stop
    (2.148, 0.435, (1.544, 55.9)),
    (107.532, 0.1, None),  # 5
    (2.339, 0.18, (1.64, 23.3)),
    (1.43, 0.31, None),
    (6.994, 0.685, (1.535, 55.7)),
    (-2.533, 0.383, None),
    (-0.742, 0.398, (1.64, 23.3)),  # 10
    (-1.152, 0.039, None),
    (1.457, 0.84, (1.535, 55.7)),
    (1.318, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.296, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-85.752, -5.1192e-02, 1.6728e-02, -9.8534e-03, 1.0658e-02, -5.4528e-03, 9.7489e-04, 0.0),
    2: (20.0, -1.1959e-01, 9.0932e-02, -3.8656e-02, 7.4377e-03, 0.0, 0.0, 0.0),
    4: (-4.9562, -4.9836e-02, -6.3724e-02, 1.2643e-01, -1.4463e-01, 0.0, 0.0, 0.0),
    5: (20.0, -1.3239e-01, 7.0446e-02, -6.3512e-02, -6.2667e-02, 5.774e-02, -3.6405e-02, 0.0),
    6: (-22.411, -7.7837e-02, 1.4401e-01, -2.409e-02, -1.1692e-01, 4.9957e-02, 7.8168e-03, 0.0),
    7: (-8.0516, 3.7444e-02, -1.2653e-03, 1.0769e-01, -1.8716e-01, 1.072e-01, -2.2683e-02, 0.0),
    8: (17.849, -4.5183e-02, 4.7386e-03, 6.2682e-03, -2.6738e-02, -1.4501e-02, 6.419e-02, -3.1162e-02),
    9: (2.2441, 2.6456e-02, -5.612e-03, 1.3092e-02, 1.2086e-02, -1.1219e-02, 4.6114e-03, 0.0),
    10: (-3.5095, -6.2446e-02, -2.3088e-02, 1.2152e-01, -4.4737e-02, -6.5158e-03, 3.1235e-03, 3.1958e-04),
    11: (-0.75475, 1.139e-01, -4.3838e-02, 2.2547e-02, 1.0067e-02, -2.9861e-03, -2.5929e-03, 7.5978e-04),
    12: (-9.2681, -1.6262e-01, 6.5272e-02, -4.2753e-02, 2.0539e-02, -5.9317e-03, 8.6375e-04, -5.3654e-05),
    13: (-4.5579, -7.6758e-02, 2.8945e-02, -1.0156e-02, 2.4107e-03, -3.8175e-04, 3.4666e-05, -1.3886e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9651759B2/embodiment-2")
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
