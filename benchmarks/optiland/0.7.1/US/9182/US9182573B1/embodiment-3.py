"""US9182573B1/embodiment-3: wide-angle lens, 5 elements, 2.68 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.68 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.318, 0.34, (1.533, 55.7)),  # 1: stop
    (3.78, 0.1, None),
    (1.742, 0.25, (1.544, 55.9)),
    (1.966, 0.19, None),
    (19.186, 0.79, (1.533, 55.7)),  # 5
    (-1.491, 0.26, None),
    (-0.464, 0.28, (1.65, 21.4)),
    (-0.831, 0.03, None),
    (0.892, 0.86, (1.533, 55.7)),
    (1.386, 0.48, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.939, 1.8721e-02, 8.7992e-02, -3.5098e-01, 3.9236e-01, -2.0339e-02, -3.6738e-01, 0.0),
    2: (-10.0, -2.5731e-01, 2.184e-01, -2.3439e-01, 5.5266e-02, -3.0704e-01, 1.2978e-01, -6.8278e-02),
    3: (-2.6466, -3.4137e-01, 8.7612e-02, -1.6378e-01, -5.2693e-01, 1.6607e+00, -1.8884e+00, 0.0),
    4: (1.2263, -1.7168e-01, -1.9879e-01, 1.2509e-01, 6.848e-02, -2.4772e-01, 9.2492e-02, 0.0),
    5: (50.0, -4.6447e-02, -1.5991e-02, -5.9608e-02, -3.7098e-02, 9.6679e-02, -2.7665e-02, 0.0),
    6: (-0.85676, -8.7186e-02, -7.6778e-02, -8.827e-02, 2.8992e-01, -2.8928e-01, 1.0833e-01, 0.0),
    7: (-2.9771, -2.8436e-01, 1.3488e-01, 3.7199e-02, 2.8377e-02, -1.0948e-01, 5.1962e-02, 0.0),
    8: (-4.1256, -1.8269e-01, 1.1976e-01, 3.2539e-02, -4.3114e-02, 2.5969e-03, 4.4518e-03, 0.0),
    9: (-5.6506, -2.1514e-02, -2.3952e-02, -6.0763e-03, 9.4797e-03, -3.2144e-03, 3.6789e-04, 0.0),
    10: (-3.1528, -1.3639e-02, -2.1954e-02, 1.1151e-02, -2.7039e-03, 3.2351e-04, -1.6051e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9182573B1/embodiment-3")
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
