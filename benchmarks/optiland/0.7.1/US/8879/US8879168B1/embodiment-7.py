"""US8879168B1/embodiment-7: miniature camera lens, 4 elements, 1.21 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.21 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.002, None),  # 1: stop
    (1.964, 0.379, (1.542, 62.9)),
    (-0.764, 0.071, None),
    (-1.605, 0.18, (1.633, 23.4)),
    (-20.135, 0.098, None),  # 5
    (-0.6, 0.4, (1.514, 56.8)),
    (-0.372, 0.05, None),
    (0.786, 0.24, (1.633, 23.4)),
    (0.392, 0.3, None),
    (INF, 0.145, (1.517, 64.2)),  # 10
    (INF, 0.183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.034, -7.2843e-01, -2.9183e+00, -4.9097e+00, -4.0115e+02, 0.0, 0.0, 0.0),
    3: (-22.871, -7.4869e+00, 4.8449e+01, -2.5211e+02, 4.6588e+02, 0.0, 0.0, 0.0),
    4: (-27.875, -4.1759e+00, -1.3019e+01, 3.1822e+02, -2.5505e+03, 7.2078e+03, 6.265e-07, 0.0),
    5: (-49.19, -1.9226e+00, 9.6663e+00, -5.4791e+01, 1.0263e+02, 0.0, 0.0, 0.0),
    6: (-2.008, -1.3068e+00, 2.8009e+01, -1.6558e+02, 6.2555e+02, -1.3654e+03, 1.5131e+03, -6.577e+02),
    7: (-1.4562, -8.2708e-01, 1.0785e+01, -8.0473e+01, 3.5698e+02, -6.2098e+02, 3.5265e+02, 0.0),
    8: (-18.86, 6.9571e-01, -1.2704e+01, 6.0118e+01, -1.54e+02, 2.0335e+02, -1.2947e+02, 3.1304e+01),
    9: (-3.5665, -1.3961e+00, 3.3601e+00, -5.0612e+00, 3.351e+00, -4.1787e-01, -3.7943e-01, 9.0462e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8879168B1/embodiment-7")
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
