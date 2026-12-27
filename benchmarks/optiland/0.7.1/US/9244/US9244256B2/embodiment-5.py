"""US9244256B2/embodiment-5: miniature camera lens, 5 elements, 3.66 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.66 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.122, None),  # 1: stop
    (2.82, 0.461, (1.544, 55.9)),
    (-95.775, 0.11, None),
    (3.155, 0.28, (1.639, 23.5)),
    (2.28, 0.336, None),  # 5
    (-35.664, 0.581, (1.544, 55.9)),
    (-2.237, 0.396, None),
    (-0.585, 0.38, (1.639, 23.5)),
    (-1.074, 0.05, None),
    (1.648, 1.249, (1.544, 55.9)),  # 10
    (15.055, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.782, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4739, -3.0607e-02, 8.2562e-02, -4.0922e-01, 9.4426e-01, -1.3552e+00, 1.0455e+00, -3.4628e-01),
    3: (-90.0, -5.4434e-02, 5.5194e-02, -1.9302e-01, 2.0538e-01, -1.9758e-01, 1.5965e-01, -7.2472e-02),
    4: (-89.501, 2.0298e-01, -8.2635e-01, 2.035e+00, -3.6318e+00, 3.9379e+00, -2.3137e+00, 5.5518e-01),
    5: (-2.5375, -8.8035e-02, 4.7447e-02, -4.1782e-02, -1.8491e-01, 3.4235e-01, -2.5222e-01, 7.2031e-02),
    6: (56.084, -1.0199e-01, 1.3975e-01, -5.7039e-01, 1.1766e+00, -1.4416e+00, 8.9104e-01, -2.0522e-01),
    7: (-2.3176, -1.7929e-01, 1.3288e-01, -2.8485e-01, 3.3299e-01, -1.0866e-01, -4.8608e-02, 2.8379e-02),
    8: (-1.4837, 1.0599e-01, -6.256e-01, 1.2419e+00, -1.213e+00, 7.5247e-01, -3.0281e-01, 5.8052e-02),
    9: (-0.98738, 1.2738e-01, -2.5078e-01, 3.3971e-01, -2.0873e-01, 6.1473e-02, -6.9672e-03, 1.1041e-04),
    10: (-1.646, -1.5155e-01, 9.7755e-02, -5.5174e-02, 2.0323e-02, -4.5978e-03, 5.7819e-04, -3.0289e-05),
    11: (36.034, 3.9043e-02, -3.9235e-02, 1.4836e-02, -3.7747e-03, 6.1461e-04, -5.7685e-05, 2.323e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244256B2/embodiment-5")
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
