"""US10139594B2/embodiment-5: camera lens, 4 elements, 10.01 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.01 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.322, None),  # 1: stop
    (4.068, 2.083, (1.515, 56.5)),
    (-9.203, 0.07, None),
    (27.027, 2.312, (1.66, 20.4)),
    (4.203, 0.441, None),  # 5
    (INF, 0.55, None),
    (14.613, 1.1, (1.66, 20.4)),
    (22.104, 0.267, None),
    (-2.144, 0.491, (1.544, 55.9)),
    (-2.58, 1.5, None),  # 10
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.455, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36076, -4.8605e-03, 5.4652e-04, -1.8881e-03, 1.2782e-03, -5.0475e-04, 9.9403e-05, -7.808e-06),
    3: (16.002, -2.6441e-03, -3.2403e-03, 8.9801e-04, -1.3509e-04, 1.7644e-05, -8.804e-07, 0.0),
    4: (-90.0, 4.8172e-03, -1.9032e-03, 6.5221e-04, -2.3251e-04, 7.8595e-05, -9.6523e-06, 0.0),
    5: (3.7709, -4.7071e-04, 2.356e-03, -5.9822e-05, -2.0846e-04, 1.2164e-04, 0.0, 0.0),
    7: (42.592, -4.4567e-02, 3.8927e-04, -5.0241e-03, 2.7218e-03, -7.8515e-04, 1.1479e-04, 0.0),
    8: (47.501, -5.5462e-02, 1.8235e-02, -6.0498e-03, 1.1884e-03, -1.0509e-04, 3.2857e-06, 0.0),
    9: (-0.72004, 7.4794e-03, 6.2497e-02, -3.5463e-02, 1.0205e-02, -1.6639e-03, 1.4694e-04, -5.4724e-06),
    10: (-0.58392, 2.2963e-02, 3.0435e-02, -1.617e-02, 3.8909e-03, -5.1482e-04, 3.6222e-05, -1.0223e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10139594B2/embodiment-5")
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
