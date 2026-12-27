"""US10120168B2/embodiment-6: miniature camera lens, 4 elements, 8.495 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.495 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.731, None),  # 1: stop
    (4.27309488, 1.304, (1.544, 55.96)),
    (11.22649337, 1.247, None),
    (4.654528236, 1.134, (1.643, 22.47)),
    (3.046150003, 1.113, None),  # 5
    (8.42670726, 0.678, (1.544, 55.96)),
    (-15.47796534, 1.455, None),
    (3.925934621, 1.263, (1.535, 56.27)),
    (2.81157911, 0.507, None),
    (INF, 0.5, (1.517, 64.13)),  # 10
    (INF, 1.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-7.608576, 9.904536e-03, -1.447232e-03, 1.558677e-04, -1.1015e-05),
    3: (0.0, -7.248815e-03, 4.211247e-04, -3.509205e-05, -7.469654e-07),
    4: (0.0, -1.924839e-02, -1.970297e-04, 1.786034e-04, -5.73378e-06),
    5: (0.0, -2.392397e-02, 1.362234e-04, 5.878563e-05, -4.926238e-06),
    6: (0.0, -3.173824e-03, 8.549678e-04, -1.421639e-04, 2.410112e-06),
    7: (0.0, -9.353319e-03, 2.825378e-03, -2.600144e-04, 8.833695e-06),
    8: (0.0, -2.875847e-02, 1.503355e-03, 3.860194e-06, -2.647852e-06),
    9: (-4.200297, -1.070909e-02, 4.359306e-04, -1.334552e-06, -3.556393e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10120168B2/embodiment-6")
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
