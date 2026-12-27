"""US8743483B2/embodiment-2: miniature camera lens, 6 elements, 3.6 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.6 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.937, 0.25, (1.607, 26.6)),  # 1
    (1.262, 0.238, None),
    (INF, -0.188, None),  # 3: stop
    (1.389, 0.698, (1.544, 55.9)),
    (-8.846, 0.55, None),  # 5
    (-2.057, 0.3, (1.64, 23.3)),
    (-3.844, 0.204, None),
    (1.984, 0.271, (1.544, 55.9)),
    (2.151, 0.208, None),
    (23.736, 0.371, (1.535, 56.3)),  # 10
    (-2.156, 0.167, None),
    (2.061, 0.473, (1.535, 56.3)),
    (0.875, 0.6, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.321, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.066, -5.3171e-02, -6.5256e-03, 4.0191e-02, -8.9933e-02, 8.2224e-02, -2.8374e-02, 0.0),
    2: (-0.81143, -1.6728e-01, 1.5025e-02, 1.2033e-01, -2.275e-01, 2.7828e-01, -1.3384e-01, 0.0),
    4: (-1.7911, -2.5913e-02, 3.309e-03, 3.1288e-02, -2.0533e-02, 1.9706e-03, 0.0, 0.0),
    5: (9.995, -5.8301e-02, -7.6982e-04, -7.1996e-02, 8.8314e-02, -4.7551e-02, 0.0, 0.0),
    6: (2.9045, -7.7717e-02, -3.7749e-03, -1.4182e-01, 6.5556e-01, -5.3494e-01, 1.5634e-01, 0.0),
    7: (-3.75, -1.0074e-01, -1.5352e-01, 2.4931e-01, -7.3794e-02, 1.3068e-02, -2.0858e-03, 0.0),
    8: (-1.5186, -1.2556e-02, -1.706e-01, 1.23e-01, -1.5607e-02, -1.6678e-02, 4.9765e-03, 0.0),
    9: (-12.106, 1.7642e-01, -3.5191e-01, 1.8648e-01, 4.078e-03, -4.0723e-02, 1.4364e-02, -1.5513e-03),
    10: (-9.2399, 3.203e-01, -3.3568e-01, 1.303e-01, -1.4472e-02, -7.371e-03, 2.8586e-03, -2.8412e-04),
    11: (-1.2086, 4.3213e-01, -2.6958e-01, 7.8765e-02, -8.2648e-03, -1.0707e-03, 3.1101e-04, -1.7711e-05),
    12: (-10.49, -1.8639e-01, 5.65e-02, 1.8882e-02, -1.4735e-02, 3.4317e-03, -3.5273e-04, 1.3389e-05),
    13: (-4.1873, -1.5788e-01, 9.4529e-02, -4.0574e-02, 1.1009e-02, -1.8334e-03, 1.7431e-04, -7.2562e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743483B2/embodiment-2")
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
