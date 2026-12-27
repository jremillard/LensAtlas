"""US10302916B2/embodiment-1: miniature camera lens, 4 elements, 3.31 mm, f/1.39. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.31 / 1.39

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.003, None),  # 1: stop
    (2.645, 0.833, (1.548, 40.4)),
    (-21.655, 0.147, None),
    (INF, 0.274, None),
    (-95.238, 0.29, (1.647, 19.5)),  # 5
    (142.857, 0.615, None),
    (-0.833, 0.456, (1.548, 40.4)),
    (-1.062, -0.553, None),
    (INF, 0.597, None),
    (1.546, 1.069, (1.647, 19.5)),  # 10
    (1.792, 1.0, None),
    (INF, 0.3, (1.51, 64.2)),
    (INF, 0.072, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.1547, 4.6806e-02, -3.0515e-02, -1.0229e-02, 1.5433e-02, -8.9775e-03, 1.1879e-06, 0.0),
    3: (-23.073, -2.4862e-02, -5.5807e-02, 2.6331e-02, -9.4641e-03, 9.9636e-04, -2.8657e-06, 0.0),
    5: (6.0, 7.0417e-02, -3.2037e-01, 3.5737e-01, -2.9721e-01, 1.3723e-01, -2.2846e-02, 0.0),
    6: (2.0, 1.1148e-01, -2.0553e-01, 9.4106e-02, 5.5746e-02, -1.0938e-01, 5.6059e-02, -9.2752e-03),
    7: (-0.9997, 5.1892e-01, -7.2258e-01, 6.4627e-01, -3.1417e-01, 8.5786e-02, -1.0773e-02, 1.6366e-04),
    8: (-0.6018, 1.8112e-01, -3.4049e-01, 5.5632e-01, -5.5749e-01, 3.3579e-01, -1.0072e-01, 1.1588e-02),
    10: (-1.9751, -1.4915e-01, 8.4969e-02, -3.3056e-02, 6.4685e-03, 6.3911e-06, -2.5169e-04, 3.2199e-05),
    11: (-0.63848, -1.4883e-01, 6.4422e-02, -2.6382e-02, 6.8338e-03, -1.009e-03, 6.3391e-05, -1.0794e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10302916B2/embodiment-1")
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
