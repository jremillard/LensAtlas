"""US8358473B2/table-13: miniature camera lens, 4 elements, 3.13 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.13 / 2.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.50479, 0.392, (1.544, 55.9)),  # 1
    (-15.4633, 0.0, None),
    (INF, 0.095, None),  # 3: stop
    (3.0022, 0.23, (1.65, 21.4)),
    (1.40773, 0.498, None),  # 5
    (-2.01607, 0.518, (1.544, 55.9)),
    (-1.68636, 0.504, None),
    (0.89813, 0.461, (1.535, 56.3)),
    (0.78276, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.577288, -2.86605e-03, -7.40912e-02, 1.08651e-01, -5.33183e-01, 0.0, 0.0),
    2: (-77.1819, -4.84015e-02, -2.04905e-02, -4.65126e-01, 3.69782e-01, 0.0, 0.0),
    4: (-20.7552, 1.7087e-02, 1.24401e-02, -2.16253e-01, 1.59852e-01, 0.0, 0.0),
    5: (2.52529, -1.84313e-01, 1.80039e-01, -1.06982e+00, 2.16711e+00, -3.10136e+00, 0.0),
    6: (-1.01966, -2.76894e-01, 1.70832e-01, -5.55414e-01, 2.84243e-01, 8.72022e-01, 0.0),
    7: (-0.00170971, -4.92814e-01, 7.62946e-01, -9.98371e-01, 5.27915e-01, 0.0, 0.0),
    8: (-4.16589, -2.62394e-01, 1.15773e-01, -2.10067e-02, 2.54852e-05, 6.07347e-04, -6.41574e-05),
    9: (-3.65374, -1.6566e-01, 7.15984e-02, -2.60721e-02, 6.44296e-03, -1.04292e-03, 8.9379e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358473B2/table-13")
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
