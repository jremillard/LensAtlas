"""US10031318B2/embodiment-8: miniature camera lens, 6 elements, 4.88 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.88 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.335, None),  # 1: stop
    (1.819, 0.8, (1.545, 56.1)),
    (-118.322, 0.05, None),
    (-10.773, 0.25, (1.66, 20.4)),
    (12.03, 0.333, None),  # 5
    (-10.842, 0.482, (1.578, 36)),
    (-22.33, 0.119, None),
    (26.462, 0.34, (1.66, 20.4)),
    (17.487, 0.566, None),
    (4.26, 0.747, (1.545, 56.1)),  # 10
    (36.394, 0.437, None),
    (3.613, 0.408, (1.515, 56.5)),
    (1.407, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.358, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.65182, -1.4511e-02, -8.1773e-03, -7.9346e-03, 3.958e-03, -2.7864e-03, -2.3252e-03, 0.0),
    3: (-90.0, -3.6107e-02, 4.4454e-02, -2.2331e-02, -2.8832e-02, 3.062e-02, -1.0832e-02, 0.0),
    4: (-88.11, -1.6259e-02, 6.2125e-02, 1.8454e-02, -1.1204e-01, 1.1497e-01, -3.7823e-02, 0.0),
    5: (-58.867, 3.7601e-03, 5.43e-02, -8.5697e-02, 1.669e-01, -2.0776e-01, 1.463e-01, -3.5416e-02),
    6: (-90.0, -9.2746e-02, 1.7729e-02, -1.0269e-01, 2.0688e-01, -2.0044e-01, 8.1151e-02, 0.0),
    7: (-27.917, -1.4658e-01, 1.1207e-01, -1.9507e-02, -1.5641e-01, 2.2862e-01, -1.4e-01, 3.2829e-02),
    8: (24.969, -2.2498e-01, 2.488e-01, -1.6727e-01, 3.7468e-02, 1.2702e-02, -9.3302e-03, 0.0),
    9: (1.4162, -1.6623e-01, 1.5082e-01, -7.9538e-02, 2.1067e-02, -2.9343e-05, -1.7802e-03, 4.3231e-04),
    10: (-11.629, -2.7564e-02, -1.7887e-02, 1.3985e-03, 9.3918e-03, -6.9034e-03, 1.7871e-03, -1.5491e-04),
    11: (90.0, 3.8041e-02, -6.1005e-02, 3.2389e-02, -9.6867e-03, 1.6044e-03, -1.3547e-04, 4.5016e-06),
    12: (-69.278, -1.2093e-01, 1.2187e-02, 8.5223e-03, -2.8907e-03, 3.8813e-04, -2.4758e-05, 6.1969e-07),
    13: (-7.6911, -7.3368e-02, 1.5798e-02, -1.0468e-03, -3.8661e-04, 1.0508e-04, -1.0052e-05, 3.4168e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031318B2/embodiment-8")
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
