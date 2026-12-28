"""US8432622B2/embodiment-3: miniature camera lens, 4 elements, 2.8 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.8 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.98937, 2.1, (1.634, 23.8)),  # 1
    (1.64147, 3.153, None),
    (INF, 0.15, None),  # 3: stop
    (-2.35573, 0.971, (1.544, 55.9)),
    (-1.01166, 0.179, None),  # 5
    (-22.4485, 0.5, (1.634, 23.8)),
    (1.49481, 0.212, None),
    (3.9783, 2.11, (1.544, 55.9)),
    (-1.57509, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 1.609, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.735887, 2.24372e-03, -2.07802e-04, 1.11479e-05, -2.8031e-07),
    2: (-0.612549, 6.34022e-04, -5.75554e-03, 9.53804e-04, -1.2158e-04),
    4: (1.24526, -9.15033e-02, 1.3215e-01, -3.36621e-01, 2.73675e-01),
    5: (-3.39871, -1.24604e-01, 6.82073e-02, -4.9889e-02, 2.24979e-02),
    6: (11.0877, -2.46842e-02, 5.27032e-03, 4.69719e-03, -9.97326e-04),
    7: (-7.9138, -1.66611e-02, 3.53657e-03, -1.10088e-03, 1.75648e-04),
    8: (-1.57472, -4.2702e-03, -9.94687e-04, 2.62537e-04, -1.57383e-06),
    9: (-0.806301, 1.70468e-02, -3.06151e-03, 8.39128e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-3")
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
