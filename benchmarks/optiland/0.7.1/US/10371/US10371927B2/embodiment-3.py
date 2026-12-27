"""US10371927B2/embodiment-3: miniature camera lens, 6 elements, 7.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.01 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.562, None),  # 1: stop
    (1.693, 0.934, (1.544, 55.9)),
    (-4.689, 0.059, None),
    (-13.477, 0.308, (1.639, 23.5)),
    (4.074, 0.498, None),  # 5
    (-8.604, 0.24, (1.544, 55.9)),
    (4.31, 0.838, None),
    (3.085, 0.28, (1.65, 21.4)),
    (2.563, 0.79, None),
    (-9.83, 0.772, (1.65, 21.4)),  # 10
    (-1.932, 0.199, None),
    (-1.016, 0.3, (1.583, 30.2)),
    (-2.798, 0.3, None),
    (INF, 0.238, (1.517, 64.2)),
    (INF, 0.308, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13782, 1.1137e-02, -8.0834e-03, 1.9059e-02, -1.6088e-02, 5.7825e-03, 0.0),
    3: (-18.378, -5.5895e-04, 6.1599e-02, -7.9476e-02, 6.2299e-02, -1.8987e-02, 0.0),
    4: (-90.0, -7.3809e-02, 1.7163e-01, -1.4547e-01, 1.0308e-01, -3.8693e-02, 0.0),
    5: (0.88154, -8.1994e-02, 2.486e-01, -2.4903e-01, 3.2442e-01, -1.6464e-01, 6.9474e-03),
    6: (-36.895, 7.1702e-02, 6.2575e-02, 5.1898e-03, 7.5371e-03, -2.6301e-02, 0.0),
    7: (14.676, 7.1109e-02, 6.6739e-02, -1.2188e-01, 1.5978e-01, -9.768e-02, 0.0),
    8: (-26.168, -7.5326e-03, -3.2116e-03, -3.1266e-03, -7.1286e-04, 0.0, 0.0),
    9: (-17.283, 7.2144e-03, 6.8522e-03, 1.3383e-03, -1.6455e-03, 0.0, 0.0),
    10: (41.904, -1.1153e-02, -6.106e-02, 3.3709e-02, -9.7092e-03, 1.5049e-03, 1.004e-04),
    11: (-29.068, -3.6939e-02, -5.8077e-02, 3.7283e-02, -1.1937e-02, 1.414e-03, 1.4015e-05),
    12: (-9.0207, -2.333e-01, 1.824e-01, -7.0186e-02, 1.3185e-02, -9.451e-04, 2.0956e-06),
    13: (-0.93538, -1.5854e-01, 1.3931e-01, -5.4561e-02, 1.1524e-02, -1.3406e-03, 6.437e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10371927B2/embodiment-3")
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
