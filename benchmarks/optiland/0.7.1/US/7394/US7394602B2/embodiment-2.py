"""US7394602B2/embodiment-2: miniature camera lens, 3 elements, 2.89 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.89 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.01836, 0.602, (1.543, 60.3)),  # 1
    (3.824, 0.053, None),
    (INF, 0.528, None),  # 3: stop
    (-0.62407, 0.35, (1.632, 23.4)),
    (-0.89356, 0.07, None),  # 5
    (2.02762, 0.697, (1.53, 55.8)),
    (2.59896, 0.15, None),
    (INF, 0.3, (1.517, 64.1)),
    (INF, 0.05, None),
    (INF, 0.55, (1.517, 64.1)),  # 10
    (INF, 0.301, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.448235, 3.6567e-02, 9.28051e-02, -1.73164e-01, 0.0, 0.0),
    2: (-33.1506, 5.121e-02, -6.00915e-01, 1.02124e+00, 0.0, 0.0),
    4: (-1.12702, -1.36123e-01, -2.91997e+00, 1.79892e+01, -6.29711e+01, 6.53559e+01),
    5: (-0.181125, -8.93404e-02, 5.88791e-01, 1.64984e-01, 0.0, 0.0),
    6: (-29.0359, -1.24396e-01, 1.34962e-01, -7.5636e-02, 2.09185e-02, -2.34988e-03),
    7: (-6.90682, -1.68098e-01, 6.08137e-02, -2.3583e-02, 6.08246e-03, -1.07127e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7394602B2/embodiment-2")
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
