"""US9201217B2/embodiment-11: miniature camera lens, 5 elements, 3.37 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.37 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.5243, 0.52, (1.546, 55.9)),
    (-4.6, 0.033, None),
    (-3.0806, 0.28, (1.584, 30.1)),
    (28.9911, 0.24, None),  # 5
    (-47.8724, 0.28, (1.633, 23.6)),
    (4.6105, 0.17, None),
    (-4.8489, 1.0, (1.546, 55.9)),
    (-0.7867, 0.58, None),
    (-0.5814, 0.58, (1.546, 55.9)),  # 10
    (-1.9108, 0.1, None),
    (INF, 0.21, (1.517, 64)),
    (INF, 0.48, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-2.4549, 7.6413e-02, -3.4373e-02, -5.5263e-02, 7.04e-02, -3.6315e-01, 1.6045e-01, 0.0, 0.0),
    3: (-90.0, -3.5832e-02, 2.0348e-01, -6.5808e-01, 5.9056e-01, -2.4534e-01, 1.1568e-01, 0.0, 0.0),
    4: (-37.7122, 2.086e-02, 3.4524e-01, -7.7541e-01, 6.1952e-01, 4.1722e-01, -4.0215e-01, 0.0, 0.0),
    5: (90.0, -9.0358e-02, 9.8685e-02, -3.9379e-01, 4.3136e-01, -5.4791e-01, 1.2179e-01, 0.0, 0.0),
    6: (90.0, -6.7089e-01, 2.2219e-01, -6.3976e-02, -1.3495e+00, 2.2596e+00, -9.1512e-01, 0.0, 0.0),
    7: (-40.6081, -4.9191e-01, 6.5081e-01, -2.9957e-01, -1.6327e-01, 1.1289e-01, 8.0987e-02, 0.0, 0.0),
    8: (9.5874, -2.0214e-01, 2.5223e-01, 4.3955e-01, -4.2259e-01, -1.378e+00, 2.2143e+00, -9.823062e-01, 0.0),
    9: (-2.5706, -1.8374e-01, 1.4802e-01, -6.0734e-02, 3.3157e-02, -9.3996e-03, -1.081e-02, 2.598355e-03, 0.0),
    10: (-3.4503, 1.3685e-01, -2.531e-03, -1.5178e-01, 1.0973e-01, -3.1688e-03, -2.8247e-02, 1.1931e-02, -1.513e-03),
    11: (-31.4395, 1.9479e-01, -1.4606e-01, 5.1308e-02, -8.9341e-03, 2.7709e-04, 1.4795e-04, -2.2012e-05, 9.97e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201217B2/embodiment-11")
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
