"""US10782506B2/embodiment-9: wide-angle lens, 6 elements, 1.76 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.76 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.377, 0.674, (1.534, 55.9)),  # 1
    (10.087, 0.468, None),
    (INF, 0.074, None),  # 3: stop
    (-6.809, 0.241, (1.669, 19.5)),
    (-16.288, 0.04, None),  # 5
    (6.437, 0.683, (1.544, 56)),
    (-0.972, -0.2, None),
    (INF, 0.24, None),
    (-121.662, 0.662, (1.544, 56)),
    (-1.642, 0.276, None),  # 10
    (-0.587, 0.325, (1.669, 19.5)),
    (-1.044, 0.287, None),
    (1.073, 0.3, (1.66, 20.4)),
    (0.929, 0.4, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (4.5993, 1.9398e-01, -1.2499e-01, 7.9905e-02, -3.4591e-02, 9.7709e-03, -1.5355e-03, 1.0047e-04),
    2: (86.367, 4.166e-01, -8.981e-01, 3.6554e+00, -1.0124e+01, 1.7038e+01, -1.4766e+01, 4.909e+00),
    4: (-78.745, -3.5101e-01, 1.6706e+00, -3.0538e+01, 2.6641e+02, -1.2906e+03, 3.1693e+03, -3.3296e+03),
    5: (51.819, -1.319e-01, -1.4466e+00, 7.5809e+00, -6.1157e+00, -5.055e+01, 1.45e+02, -1.299e+02),
    6: (43.596, -7.1019e-02, -1.1054e+00, 5.9078e+00, -9.3006e+00, 2.9644e+00, 6.0485e+00, -4.6405e+00),
    7: (-0.35952, 8.7356e-02, 1.8912e-01, -2.7339e+00, 8.9196e+00, -1.5318e+01, 1.5975e+01, -6.8629e+00),
    9: (-88.437, 6.3764e-02, -8.6371e-02, -3.4406e-01, 6.4314e-01, -1.9612e-01, -2.1771e-01, 1.2319e-01),
    10: (-1.3418, -4.6683e-02, -3.8595e-01, 2.463e+00, -5.4965e+00, 5.4777e+00, -2.5112e+00, 4.3721e-01),
    11: (-1.6205, 3.7142e-01, -1.7434e+00, 5.6606e+00, -9.4224e+00, 8.2432e+00, -3.6241e+00, 6.3296e-01),
    12: (-0.88484, 2.4637e-01, -4.6967e-01, 7.3178e-01, -3.9754e-01, 4.5865e-02, 2.3847e-02, -5.7013e-03),
    13: (-1.3922, -6.4745e-01, 3.647e-01, -1.0781e+00, 1.4044e+00, -7.7629e-01, 1.9838e-01, -1.9465e-02),
    14: (-0.95905, -5.5862e-01, 1.756e-01, 4.509e-02, -8.0645e-02, 3.7678e-02, -7.9595e-03, 6.4499e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10782506B2/embodiment-9")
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
