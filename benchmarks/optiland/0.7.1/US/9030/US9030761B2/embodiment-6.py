"""US9030761B2/embodiment-6: miniature camera lens, 3 elements, 2.94 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.94 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.684, 0.52, (1.633, 23.4)),  # 1
    (-37.2, 0.035, None),
    (INF, 0.546, None),  # 3: stop
    (-1.467, 0.623, (1.53, 55.8)),
    (-1.108, 0.247, None),  # 5
    (-100.0, 0.628, (1.543, 56.5)),
    (69.061, 0.77, None),
    (INF, 0.33, (1.517, 64.2)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-18.497, 5.2975e-02, 1.0992e-01, -2.6978e-01, 9.1571e-03, 7.7993e-02, 6.8894e-01, -7.8371e-01),
    2: (-90.0, 1.4871e-01, -1.2147e+00, 3.2567e+00, -4.9744e-01, -2.0319e+00, -4.8005e+00, -4.096e+01),
    4: (0.4061, -1.6938e-01, 4.3158e-01, 3.9655e-01, -5.1112e-01, 8.0052e-03, -3.2178e-05, -9.8368e-05),
    5: (0.046024, 5.0599e-02, -5.1487e-03, 1.2162e-01, 9.3797e-02, 8.451e-05, -3.3301e-04, -1.3275e-03),
    6: (90.0, 1.8474e-02, 1.419e-01, -6.9049e-01, 9.4075e-01, -6.3236e-01, 2.0663e-01, -2.7206e-02),
    7: (-35.029, 9.4152e-02, -1.3921e-01, 5.5464e-02, -7.9233e-03, -1.0842e-03, 1.7593e-04, 6.6956e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030761B2/embodiment-6")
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
