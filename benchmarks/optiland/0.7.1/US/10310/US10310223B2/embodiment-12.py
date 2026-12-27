"""US10310223B2/embodiment-12: miniature camera lens, 6 elements, 8.99 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.99 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.85, None),  # 1: stop
    (3.196, 1.6, (1.544, 55.9)),
    (-11.877, 0.141, None),
    (-4.104, 0.4, (1.639, 23.3)),
    (12.144, 0.505, None),  # 5
    (1.963, 0.709, (1.66, 20.4)),
    (2.225, 2.155, None),
    (-1.308, 0.5, (1.639, 23.3)),
    (-1.875, 0.1, None),
    (7.916, 0.812, (1.544, 55.9)),  # 10
    (-3.229, 0.419, None),
    (-3.021, 0.983, (1.515, 56.5)),
    (-10.066, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.859, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.092116, 3.0646e-04, -6.1711e-05, 0.0, 0.0, 0.0, 0.0),
    3: (22.242, 1.2768e-02, -9.0967e-04, -1.7983e-04, 4.0513e-05, 0.0, 0.0),
    4: (-22.41, 2.6269e-02, -4.1586e-03, 1.5079e-04, 1.9392e-05, 0.0, 0.0),
    5: (-50.774, 3.2729e-02, -2.3266e-03, 1.5746e-04, -6.1928e-05, 1.6018e-05, 0.0),
    6: (-3.569, 1.3057e-02, -7.8569e-04, 2.4389e-04, -1.5484e-04, 1.6476e-05, 0.0),
    7: (-1.1116, -1.6668e-02, 1.5712e-03, 4.31e-04, -5.7035e-04, 7.902e-05, 0.0),
    8: (-2.8738, -5.0856e-02, 2.2352e-02, -1.1795e-02, 3.3245e-03, -3.0698e-04, 0.0),
    9: (-4.7512, -4.5909e-02, 2.2003e-02, -8.6563e-03, 2.0331e-03, -1.8002e-04, 5.1313e-06),
    10: (8.2974, -3.4282e-02, 9.6734e-03, -2.7354e-03, 3.3692e-04, -1.5209e-05, 0.0),
    11: (0.15687, 3.2353e-02, 1.3218e-03, -1.5282e-03, 1.9805e-04, -7.5355e-06, 0.0),
    12: (-0.71699, 7.7633e-02, -1.6924e-02, 2.7254e-03, -3.0249e-04, 1.9304e-05, -5.0715e-07),
    13: (8.287, 2.2151e-02, -7.3593e-03, 1.3807e-03, -1.4232e-04, 6.8176e-06, -8.2786e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310223B2/embodiment-12")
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
