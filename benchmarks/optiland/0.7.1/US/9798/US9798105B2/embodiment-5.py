"""US9798105B2/embodiment-5: wide-angle lens, 4 elements, 1.54 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.54 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.462, 2.322, (1.535, 56.3)),  # 1
    (2.447, 3.077, None),
    (-6.024, 2.3, (1.66, 20.4)),
    (10.255, 0.054, None),
    (INF, 0.181, None),  # 5: stop
    (1.437, 1.236, (1.535, 56.3)),
    (-1.16, 0.131, None),
    (139.354, 0.438, (1.634, 23.8)),
    (1.62, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.174, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-99.0, 1.3691e-02, -7.1669e-04, 1.4549e-05, -8.7905e-08, 0.0),
    2: (-15.373, 1.215e-01, -1.4282e-02, 6.0079e-04, 0.0, 0.0),
    3: (-1.0, -2.9611e-02, -2.1722e-03, 4.817e-03, -9.3341e-04, 0.0),
    4: (50.0, -1.5214e-01, 2.1564e-01, -1.2576e-01, 9.1042e-03, 0.0),
    6: (-3.005, -9.4133e-02, 9.3188e-02, -8.7724e-02, 0.0, 0.0),
    7: (-1.6778, 1.7812e-02, -1.4595e-01, 1.3354e-01, -5.9867e-02, 0.0),
    8: (1.9139, -1.4161e-01, -3.2957e-02, 1.0639e-01, -4.1755e-02, 6.8161e-03),
    9: (-4.9937, -8.613e-02, 7.4401e-02, -2.0314e-02, 8.6216e-03, -1.4211e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-5")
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
