"""US10545315B2/embodiment-12: camera lens, 5 elements, 11.2 mm, f/3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.2 / 3.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.515, None),  # 1: stop
    (3.117, 1.797, (1.545, 56.1)),
    (-7.595, 0.091, None),
    (-4.133, 0.4, (1.639, 23.5)),
    (4.427, 0.592, None),  # 5
    (3.431, 1.73, (1.661, 20.3)),
    (-29.602, 0.1, None),
    (INF, 0.397, None),
    (-5.474, 0.4, (1.661, 20.3)),
    (-10.858, 0.403, None),  # 10
    (-28.112, 0.416, (1.584, 28.2)),
    (7.735, 1.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 2.891, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.142, -2.7752e-03, -4.4477e-04, -2.974e-04, 7.9753e-05, -1.5365e-05, 0.0),
    3: (11.232, 4.4174e-02, -3.3846e-02, 1.3921e-02, -3.3678e-03, 3.6462e-04, 0.0),
    4: (-7.3954, 5.9992e-02, -4.285e-02, 1.9032e-02, -5.1143e-03, 5.9261e-04, 0.0),
    5: (-21.248, 4.2334e-02, -8.1557e-03, 5.5814e-05, 2.6845e-03, -1.4587e-03, 2.3195e-04),
    6: (2.2035, -3.1541e-02, 9.8372e-03, -3.9765e-03, 1.3675e-03, -2.6545e-04, 2.3058e-06),
    7: (-99.0, -4.0984e-02, 6.892e-03, 3.0414e-03, -1.1585e-03, 8.312e-05, 0.0),
    9: (7.9758, 6.2113e-03, -9.6191e-03, 1.6246e-02, -9.6065e-03, 2.056e-03, -1.5047e-04),
    10: (-59.177, 5.509e-02, -1.3369e-02, 1.6459e-02, -1.1937e-02, 3.2755e-03, -3.1772e-04),
    11: (-10.525, -4.7559e-02, 8.3095e-03, 8.8778e-03, -8.5198e-03, 2.8986e-03, -3.7842e-04),
    12: (-15.077, -7.0788e-02, 2.4295e-02, -7.9708e-03, 1.4076e-03, -1.3844e-04, 6.0067e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10545315B2/embodiment-12")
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
