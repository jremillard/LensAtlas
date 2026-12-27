"""US9977224B2/embodiment-7: miniature camera lens, 6 elements, 5.87 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.87 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.298, 1.8, (1.535, 55.8)),  # 1
    (-4.989, 0.135, None),
    (INF, 0.035, None),  # 3: stop
    (-3.19, 0.239, (1.66, 20.4)),
    (-6.892, 0.033, None),  # 5
    (8.213, 0.418, (1.535, 55.8)),
    (3.719, 0.95, None),
    (71.522, 0.428, (1.639, 23.3)),
    (-14.975, 0.052, None),
    (-4.094, 0.386, (1.583, 30.2)),  # 10
    (6.333, 0.05, None),
    (3.871, 1.175, (1.639, 23.3)),
    (6.18, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.4348, 1.1686e-02, -1.3727e-03, 9.4671e-04, -2.8743e-04, 1.2894e-05, 0.0, 0.0),
    2: (4.5883, 9.0062e-02, -5.4982e-02, 1.9638e-02, -3.6635e-03, 2.9011e-04, 0.0, 0.0),
    4: (-8.4535, 2.4532e-01, -2.0935e-01, 9.4525e-02, -2.0241e-02, 1.6875e-03, 0.0, 0.0),
    5: (18.586, 3.6569e-01, -2.3257e-01, 2.4508e-02, 3.8432e-02, -9.6868e-03, 0.0, 0.0),
    6: (-73.764, 1.9073e-01, -6.0886e-02, -8.5385e-02, 7.5586e-02, -1.5883e-02, 0.0, 0.0),
    7: (-25.767, 3.5774e-02, 1.9839e-02, -4.7988e-02, 2.7582e-02, -6.1284e-03, 0.0, 0.0),
    8: (-90.0, -1.0849e-01, 8.9753e-02, -1.7743e-01, 1.5057e-01, -8.4192e-02, 2.0751e-02, 0.0),
    9: (-90.0, -2.886e-01, 3.1155e-01, -3.3495e-01, 2.5458e-01, -1.1325e-01, 2.1213e-02, 0.0),
    10: (-11.289, -1.95e-01, 2.2713e-01, -2.2484e-01, 1.7454e-01, -7.7825e-02, 1.3541e-02, 0.0),
    11: (4.3508, -4.4463e-02, 1.2179e-02, 2.9818e-03, -6.4288e-03, 2.2137e-03, -2.501e-04, 0.0),
    12: (-38.6, -4.6507e-02, -2.2174e-02, 5.059e-02, -3.437e-02, 1.169e-02, -1.9837e-03, 1.3282e-04),
    13: (5.357, -4.8517e-02, 4.0813e-03, 1.2076e-03, -8.2087e-04, 1.7149e-04, -1.1399e-05, -2.065e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9977224B2/embodiment-7")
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
