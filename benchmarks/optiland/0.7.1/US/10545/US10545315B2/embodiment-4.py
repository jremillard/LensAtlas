"""US10545315B2/embodiment-4: camera lens, 5 elements, 10.64 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.64 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.8, None),  # 1: stop
    (2.845, 1.428, (1.545, 56.1)),
    (-77.399, 0.114, None),
    (-11.514, 0.35, (1.65, 21.5)),
    (7.232, 0.6, None),  # 5
    (INF, 0.543, None),
    (5.576, 1.147, (1.661, 20.3)),
    (-8.33, 0.21, None),
    (-4.022, 0.354, (1.65, 21.5)),
    (57.201, 1.462, None),  # 10
    (-4.175, 0.446, (1.544, 56)),
    (-9.265, 1.41, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.615, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.13055, -1.7456e-03, 1.549e-04, -2.6536e-04, 3.2931e-05, 2.7701e-06, -1.3683e-06, 0.0),
    3: (-99.0, 5.6829e-03, -4.8483e-03, 2.354e-03, -5.3228e-04, -4.8238e-06, 1.0156e-05, 0.0),
    4: (22.373, 2.7893e-02, -1.0592e-02, 4.936e-03, -1.1786e-03, 7.331e-06, 2.238e-05, 0.0),
    5: (-15.381, 2.8517e-02, -4.7839e-03, 1.7526e-03, 7.3012e-04, -7.3245e-04, 1.2962e-04, 0.0),
    7: (-2.4334, -1.7864e-02, 2.8872e-03, -3.0046e-03, 2.6509e-03, -1.1357e-03, 1.5606e-04, 0.0),
    8: (-99.0, -7.5631e-02, 3.7874e-02, -1.2384e-02, 1.8004e-03, -5.257e-05, -8.4016e-06, 0.0),
    9: (-48.049, -7.3537e-03, 6.6338e-02, -8.4519e-02, 5.7729e-02, -2.3587e-02, 5.3967e-03, -5.2856e-04),
    10: (-99.0, 1.3057e-01, -3.785e-02, -5.4509e-03, 9.1511e-03, -3.6534e-03, 9.9616e-04, -1.5587e-04),
    11: (4.401, -1.1383e-02, 3.722e-02, -7.0828e-02, 6.5383e-02, -3.3398e-02, 8.93e-03, -9.8021e-04),
    12: (19.381, -1.6587e-02, 1.0011e-02, -1.7604e-02, 1.2965e-02, -5.2242e-03, 1.092e-03, -9.4178e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-4")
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
