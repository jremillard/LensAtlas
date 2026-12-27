"""US8649112B2/embodiment-6: miniature camera lens, 5 elements, 4.63 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.63 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41637, 0.585, (1.544, 55.9)),  # 1
    (-49.8227, 0.016, None),
    (INF, 0.05, None),  # 3: stop
    (2.7459, 0.29, (1.65, 21.4)),
    (1.34171, 0.63, None),  # 5
    (-6.0876, 0.308, (1.64, 23.3)),
    (-12.4852, 0.124, None),
    (-1.15869, 0.36, (1.64, 23.3)),
    (-1.17386, 0.05, None),
    (136.8662, 1.045, (1.544, 55.9)),  # 10
    (-90.4795, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.957, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.3524, 2.57937e-01, -2.78691e-01, 2.87085e-01, -2.51859e-01, 8.49123e-02, -1.73692e-02),
    2: (-4.53506, -1.44464e-02, 1.80072e-02, -1.25735e-01, 1.08364e-01, 3.96427e-02, -1.28206e-01),
    4: (-1.12147, -2.45589e-02, 1.17899e-01, -5.42756e-02, -8.50934e-02, 3.94072e-01, -2.56665e-01),
    5: (-1.48601, 4.26721e-02, 9.02253e-02, 1.31383e-01, -1.43994e-01, 2.94559e-01, 1.12872e-01),
    6: (18.7205, -2.26312e-01, -1.97995e-01, 2.06633e-01, -2.00674e-01, -3.85072e-01, 0.0),
    7: (28.3866, -1.49609e-01, -4.76475e-02, 7.71831e-02, -7.97931e-02, 3.37984e-02, 0.0),
    8: (-0.300773, 2.42969e-01, 9.73538e-02, -2.40319e-01, 2.89683e-01, -1.66784e-01, 3.73903e-02),
    9: (-3.09257, -3.78169e-02, 1.57643e-01, -1.18411e-01, 6.10869e-02, -2.03416e-02, 2.75628e-03),
    10: (1.0, -3.27012e-02, -9.86148e-03, 9.12201e-03, -1.02595e-03, -2.10498e-04, 2.96752e-05),
    11: (-1.0, -6.09118e-02, 1.31322e-02, -5.20752e-03, 1.26199e-03, -1.95956e-04, 1.29172e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649112B2/embodiment-6")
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
