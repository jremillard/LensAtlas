"""US10649179B2/embodiment-10: wide-angle lens, 6 elements, 2.18 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.18 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (-6.224, 0.465, (1.545, 56)),  # 1
    (1.751, 0.313, None),
    (1.453, 0.392, (1.584, 28.2)),
    (2.354, 0.302, None),
    (INF, 0.028, None),  # 5: stop
    (4.401, 0.609, (1.545, 56)),
    (-2.044, 0.191, None),
    (-99.204, 0.828, (1.545, 56)),
    (-0.964, 0.115, None),
    (-0.584, 0.355, (1.671, 19.5)),  # 10
    (-1.045, 0.396, None),
    (1.592, 0.699, (1.544, 55.9)),
    (1.294, 0.65, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.43, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-18.075, 9.8916e-02, -4.5364e-02, 1.867e-02, -5.0294e-03, 7.632e-04, -4.7555e-05, 0.0),
    2: (0.20468, 1.2976e-03, 1.7217e-01, -2.1531e-01, 2.59e-01, -9.8438e-02, 0.0, 0.0),
    3: (-7.2456, 1.4808e-01, -1.1543e-01, 2.9022e-01, -1.4018e-01, -4.2324e-02, 0.0, 0.0),
    4: (-8.3313, 1.6852e-01, 2.5262e-03, 1.2279e+00, -2.8351e+00, 3.1982e+00, 0.0, 0.0),
    6: (-11.631, -4.3387e-03, 1.3754e-01, -5.9447e-01, 1.0701e+00, -7.1005e-01, 0.0, 0.0),
    7: (-5.8671, -2.3213e-01, -1.0762e-01, 2.526e-01, -2.3611e-01, 4.9713e-02, 0.0, 0.0),
    8: (-12.244, -1.29e-01, -6.0444e-02, 2.0976e-03, 8.9558e-02, -5.8447e-02, 0.0, 0.0),
    9: (-1.4337, 3.2902e-01, -9.3533e-01, 1.1767e+00, -9.4755e-01, 3.9572e-01, -5.332e-02, 0.0),
    10: (-3.123, -6.0579e-02, -3.0656e-02, 2.2539e-01, -3.0232e-01, 1.031e-01, 0.0, 0.0),
    11: (-6.0974, -8.4092e-02, 8.9882e-02, 1.3855e-01, -2.3448e-01, 1.3609e-01, -3.6264e-02, 3.7264e-03),
    12: (-1.162, -1.9664e-01, 4.7851e-02, -4.4689e-03, -4.2152e-04, 1.5307e-04, -1.1309e-05, 0.0),
    13: (-1.16, -1.6205e-01, 5.2465e-02, -1.23e-02, 1.8613e-03, -1.6484e-04, 6.3714e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10649179B2/embodiment-10")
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
