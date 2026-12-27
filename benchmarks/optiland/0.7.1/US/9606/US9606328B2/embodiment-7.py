"""US9606328B2/embodiment-7: wide-angle lens, 7 elements, 3.39 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.39 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.442, 0.291, (1.583, 30.2)),  # 1
    (-8.665, 0.141, None),
    (INF, -0.042, None),  # 3: stop
    (3.046, 0.404, (1.544, 55.9)),
    (-9.327, 0.05, None),  # 5
    (4.03, 0.24, (1.639, 23.5)),
    (2.374, 0.352, None),
    (-118.122, 0.85, (1.544, 55.9)),
    (-5.076, 0.158, None),
    (-1.729, 0.3, (1.639, 23.5)),  # 10
    (-4.862, 0.035, None),
    (1.604, 0.66, (1.544, 55.9)),
    (7.71, 0.541, None),
    (1.088, 0.45, (1.544, 55.9)),
    (0.801, 0.64, None),  # 15
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -2.7918e-02, 3.5639e-02, -1.334e-02, 3.6662e-03, 4.8552e-03, -2.5441e-03, 0.0),
    2: (-1.0, -6.497e-02, 1.3373e-01, -2.4548e-02, -1.6794e-01, 2.4483e-01, -9.8809e-02, 0.0),
    4: (-10.051, -7.9559e-02, 1.3723e-01, -2.0515e-01, -1.1714e-01, 5.5936e-01, -4.6191e-01, 0.0),
    5: (10.067, -9.3079e-02, -5.0292e-02, 9.5414e-02, -1.7371e-01, 1.3757e-01, -7.2913e-02, 0.0),
    6: (11.608, -4.5725e-02, -1.8694e-02, 1.0812e-02, -2.9936e-02, 2.5259e-02, -1.6131e-02, 0.0),
    7: (-2.1631, 4.0571e-03, -1.2431e-02, 3.9891e-03, -6.7254e-03, 7.4773e-06, 0.0, 0.0),
    8: (-84.362, -5.8316e-02, 7.3058e-04, -1.6299e-02, -1.7222e-02, 1.9047e-02, 0.0, 0.0),
    9: (7.9917, -1.8474e-01, -2.3601e-02, 1.8042e-01, -1.5354e-01, 7.5191e-02, -3.1678e-02, 7.0572e-03),
    10: (0.52421, -1.6626e-01, 1.7091e-01, 1.1548e-01, -1.5575e-01, 5.8096e-02, -6.6933e-03, 0.0),
    11: (2.403, -2.8297e-01, 3.4813e-01, -2.1352e-01, 8.3897e-02, -1.8979e-02, 1.8046e-03, 0.0),
    12: (-8.3116, 6.2273e-02, -3.6519e-02, 7.3102e-03, -9.3557e-04, 9.6775e-05, -5.1374e-06, 0.0),
    13: (3.5518, 1.2043e-01, -6.9841e-02, 1.8051e-02, -2.6924e-03, 2.1685e-04, -7.1614e-06, 0.0),
    14: (-2.7014, -1.9075e-01, 5.6982e-02, -1.042e-02, 1.3622e-03, -1.1826e-04, 5.868e-06, -1.2376e-07),
    15: (-2.4907, -1.2897e-01, 5.2108e-02, -1.4076e-02, 2.2274e-03, -1.9785e-04, 9.2044e-06, -1.752e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606328B2/embodiment-7")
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
