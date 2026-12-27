"""US10935760B2/embodiment-9: miniature camera lens, 7 elements, 4.29 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.29 / 1.46

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.362, None),  # 1: stop
    (2.47, 0.698, (1.544, 55.9)),
    (5.398, 0.271, None),
    (-6.247, 0.24, (1.66, 20.4)),
    (-17.31, 0.04, None),  # 5
    (3.122, 0.559, (1.544, 55.9)),
    (59.109, 0.05, None),
    (6.81, 0.3, (1.65, 21.5)),
    (3.845, 0.288, None),
    (3.636, 0.35, (1.639, 23.5)),  # 10
    (2.548, 0.322, None),
    (3.882, 1.075, (1.544, 55.9)),
    (-2.179, 0.526, None),
    (-5.211, 0.45, (1.544, 55.9)),
    (1.694, 0.4, None),  # 15
    (INF, 0.13, (1.517, 64.2)),
    (INF, 0.255, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.47658, -1.4842e-02, 1.3943e-02, -3.6181e-02, 3.9178e-02, -2.386e-02, 7.3443e-03, -9.6199e-04),
    3: (4.4939, -2.23e-02, -4.0378e-02, 4.2262e-02, -4.5255e-02, 2.9079e-02, -9.1e-03, 1.0525e-03),
    4: (10.254, 2.4091e-02, -8.2773e-02, 5.8122e-02, -1.1278e-02, 0.0, 0.0, 0.0),
    5: (-6.3362, -1.4601e-02, -5.1195e-02, 4.4588e-02, -9.281e-03, 0.0, 0.0, 0.0),
    6: (-28.332, 4.0369e-02, -1.3987e-01, 1.6059e-01, -1.4109e-01, 6.9827e-02, -1.7072e-02, 1.6241e-03),
    7: (-50.0, -3.1543e-02, -9.953e-02, 1.6173e-01, -1.4333e-01, 6.8294e-02, -1.6471e-02, 1.5835e-03),
    8: (0.19394, 6.2806e-02, -2.0751e-01, 2.5284e-01, -1.7455e-01, 6.8554e-02, -1.4282e-02, 1.2201e-03),
    9: (0.83333, 7.1087e-02, -1.1034e-01, 9.5005e-02, -5.109e-02, 1.6101e-02, -2.7311e-03, 1.9452e-04),
    10: (-35.538, -8.8227e-02, 9.9316e-02, -8.1049e-02, 4.5549e-02, -1.4685e-02, 2.4799e-03, -1.7255e-04),
    11: (-25.011, -5.1346e-02, -1.3363e-02, 3.7505e-02, -2.8428e-02, 1.127e-02, -2.1747e-03, 1.6062e-04),
    12: (-27.304, 3.5136e-02, -2.1916e-02, -5.7314e-04, 6.1825e-03, -3.1136e-03, 6.518e-04, -5.1953e-05),
    13: (-3.849, 6.8037e-02, -3.2403e-02, 7.5927e-03, -1.1015e-03, 1.839e-04, -2.5565e-05, 1.3623e-06),
    14: (1.673, -6.2014e-02, 3.1594e-02, -2.3344e-02, 9.0053e-03, -1.5958e-03, 1.3157e-04, -4.1271e-06),
    15: (-8.2555, -4.5278e-02, 1.8181e-02, -5.6984e-03, 1.0403e-03, -1.0557e-04, 5.5397e-06, -1.1835e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10935760B2/embodiment-9")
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
