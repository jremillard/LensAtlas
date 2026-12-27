"""US10795119B2/embodiment-6: wide-angle lens, 6 elements, 2.75 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.75 / 1.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.681, 0.25, (1.566, 37.4)),  # 1
    (2.573, 0.54, None),
    (INF, 0.054, None),  # 3: stop
    (-200.0, 0.993, (1.545, 56.1)),
    (-1.489, 0.035, None),  # 5
    (2.94, 0.23, (1.66, 20.4)),
    (1.89, 0.252, None),
    (4.953, 0.643, (1.544, 56)),
    (4.424, 0.361, None),
    (3.887, 0.7, (1.544, 56)),  # 10
    (-2.421, 0.369, None),
    (2.662, 0.516, (1.639, 23.5)),
    (1.101, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.347, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-34.062, 2.5833e-01, -1.8459e-01, 1.5129e-01, -7.3643e-02, 1.1437e-02, 0.0, 0.0, 0.0, 0.0),
    2: (-0.039503, 3.7111e-01, -1.9388e-01, 2.6613e-01, -2.0933e-02, -4.8299e-02, 0.0, 0.0, 0.0, 0.0),
    4: (20.0, -3.1863e-02, -1.8932e-02, -1.4217e-01, 2.2527e-01, -2.1949e-01, 0.0, 0.0, 0.0, 0.0),
    5: (0.65167, 3.7836e-02, -1.2755e-01, 2.4061e-01, -2.0748e-01, 7.1658e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-0.000060505, -8.8558e-02, -3.4671e-02, -9.6663e-03, 1.0474e-01, -9.3762e-02, 2.4939e-02, 0.0, 0.0, 0.0),
    7: (-1.0, -1.4754e-01, 1.9647e-01, -3.7001e-01, 3.9852e-01, -2.0804e-01, 4.1553e-02, 0.0, 0.0, 0.0),
    8: (-24.808, -1.2209e-01, 2.038e-01, -1.3123e-01, -4.7192e-02, 1.2148e-01, -6.3957e-02, 1.1262e-02, 0.0, 0.0),
    9: (-6.3538, -2.1919e-01, 8.7787e-02, -3.737e-02, 1.8529e-02, -1.4037e-02, 6.6752e-03, -1.021e-03, 0.0, 0.0),
    10: (-78.878, 1.5813e-01, -3.5013e-01, 3.7078e-01, -2.8484e-01, 1.3233e-01, -3.3168e-02, 3.3941e-03, 0.0, 0.0),
    11: (-7.7514, 5.0102e-02, -7.6912e-02, 4.6251e-02, -3.2769e-02, 1.5162e-02, -3.5036e-03, 3.1975e-04, 0.0, 0.0),
    12: (-9.5148, -2.2009e-01, -3.9501e-02, 1.0065e-01, -7.4797e-02, 3.0141e-02, -6.7546e-03, 8.3854e-04, -5.3887e-05, 1.3952e-06),
    13: (-2.8417, -2.4158e-01, 1.5786e-01, -7.9329e-02, 2.9082e-02, -7.5557e-03, 1.3368e-03, -1.5173e-04, 9.8942e-06, -2.8058e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795119B2/embodiment-6")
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
