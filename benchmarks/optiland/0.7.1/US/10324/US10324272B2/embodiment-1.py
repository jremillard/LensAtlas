"""US10324272B2/embodiment-1: miniature camera lens, 7 elements, 6.17 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.17 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.658, None),  # 1: stop
    (1.627, 1.08, (1.544, 56)),
    (15.863, 0.158, None),
    (15.023, 0.22, (1.639, 23.5)),
    (2.868, 0.398, None),  # 5
    (9.402, 0.364, (1.544, 56)),
    (12.029, 0.277, None),
    (-11.303, 0.497, (1.639, 23.5)),
    (-9.699, 0.056, None),
    (-10.442, 0.638, (1.639, 23.5)),  # 10
    (-10.739, 0.728, None),
    (-11.38, 0.25, (1.544, 56)),
    (4.417, 0.175, None),
    (-36.851, 0.643, (1.639, 23.5)),
    (-21.707, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.167, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10386, 5.3232e-03, -3.6531e-03, 1.4474e-02, -1.1366e-02, 4.2658e-03, 0.0, 0.0),
    3: (89.967, -2.2658e-02, -9.2838e-03, 2.0467e-01, -3.3364e-01, 2.3534e-01, -6.5551e-02, 0.0),
    4: (-73.778, -1.0686e-01, 1.9523e-01, 1.2494e-01, -5.5251e-01, 4.926e-01, -1.5826e-01, 0.0),
    5: (-1.6312, -4.6145e-02, 2.7362e-01, -6.569e-02, -1.2478e-01, 7.5975e-02, 0.0, 0.0),
    6: (34.735, -1.0251e-02, 6.4442e-02, 1.2376e-01, -2.3471e-01, 1.5388e-01, -3.8658e-02, 0.0),
    7: (48.544, -2.6165e-02, 5.1237e-02, 6.0949e-02, -1.2296e-01, 8.6428e-02, -2.5005e-02, 0.0),
    8: (80.225, -3.4636e-02, 7.2759e-03, 9.9445e-03, -2.7364e-03, 0.0, 0.0, 0.0),
    9: (-43.662, 1.3868e-02, 1.0986e-03, 1.2111e-03, 1.4658e-04, 0.0, 0.0, 0.0),
    10: (-4.7885, 1.5626e-02, 4.2101e-03, -9.6101e-05, 3.8246e-04, 0.0, 0.0, 0.0),
    11: (43.254, -1.5629e-02, 2.3887e-03, 3.0543e-03, 4.5234e-04, 0.0, 0.0, 0.0),
    12: (21.46, -1.6221e-01, -3.282e-02, 7.8243e-02, -3.5566e-02, 3.2525e-03, 1.6709e-03, -3.2376e-04),
    13: (0.75009, -1.9198e-01, 4.0272e-02, 3.1591e-02, -2.7562e-02, 8.824e-03, -1.3737e-03, 9.0138e-05),
    14: (88.441, -9.4455e-02, 9.6827e-02, -4.9012e-02, 1.3964e-02, -2.3348e-03, 2.2331e-04, -9.7154e-06),
    15: (82.867, -8.5577e-02, 7.3228e-02, -3.2148e-02, 8.0531e-03, -1.1667e-03, 9.2268e-05, -3.0738e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10324272B2/embodiment-1")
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
