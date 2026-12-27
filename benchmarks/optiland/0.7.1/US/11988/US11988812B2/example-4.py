"""US11988812B2/example-4: miniature camera lens, 8 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2366, None),  # 1: stop
    (2.4634, 0.2535, (1.59, 68.3)),
    (5.3048, 0.3307, None),
    (-100.0, 0.2, (1.49, 70.3)),
    (-5.9994, 0.1, None),  # 5
    (3.7472, 0.2, (1.76, 27.6)),
    (2.214, 0.2974, None),
    (-8.8256, 0.6529, (1.62, 60.3)),
    (-2.0337, 0.1, None),
    (-6.9243, 0.44, (1.69, 50.5)),  # 10
    (-6.8724, 0.1055, None),
    (2.1386, 0.2, (1.7, 30.3)),
    (2.077, 0.8743, None),
    (9.0033, 0.3513, (1.55, 56.1)),
    (-24.0706, 0.4849, None),  # 15
    (-4.0312, 0.2, (1.65, 44.7)),
    (3.7396, 0.2132, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.0811, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.4544, -7.9e-03, 1.5202e-02, -1.1805e-01, 3.914e-01, -7.11e-01, 7.6558e-01, -4.8959e-01, 1.7287e-01, -2.652e-02),
    3: (8.707, -1.843e-02, -8.732e-02, 4.2489e-01, -1.2675e+00, 2.3925e+00, -2.8429e+00, 2.0536e+00, -8.2232e-01, 1.3949e-01),
    4: (-99.0, -6.425e-02, -5.476e-02, 6.967e-02, -1.9192e-01, 6.0624e-01, -1.0446e+00, 9.6521e-01, -4.6221e-01, 9.0715e-02),
    5: (-13.2228, -5.112e-02, -1.6536e-01, 3.6761e-01, -4.299e-01, 2.5948e-01, -4.868e-02, -2.662e-02, 1.1462e-02, -4.5e-05),
    6: (2.6871, -1.6191e-01, -1.1711e-01, 2.6675e-01, -1.403e-01, -2.9181e-01, 5.7996e-01, -4.4658e-01, 1.6689e-01, -2.509e-02),
    7: (-0.1248, -1.3682e-01, -7.711e-02, 2.7348e-01, -3.8332e-01, 3.1582e-01, -1.6299e-01, 5.3108e-02, -1.015e-02, 8.75e-04),
    8: (-16.9582, 9.384e-03, -4.05e-03, -8.18e-03, 4.6246e-02, -6.527e-02, 3.3673e-02, -3.51e-03, -2.15e-03, 4.97e-04),
    9: (0.0903, -7.38e-03, 4.555e-02, -7.627e-02, 9.1042e-02, -6.124e-02, 2.1566e-02, -3.27e-03, 5.96e-05, 5.14e-06),
    10: (-5.8759, -2.482e-02, 3.4675e-02, -7.016e-02, 9.6552e-02, -8.208e-02, 4.3187e-02, -1.378e-02, 2.464e-03, -1.9e-04),
    11: (-12.0671, -8.276e-02, 5.7509e-02, -7.225e-02, 7.1664e-02, -4.927e-02, 2.2681e-02, -6.73e-03, 1.176e-03, -9.2e-05),
    12: (0.2257, -1.1168e-01, 2.3105e-02, -4.645e-02, 6.1014e-02, -4.907e-02, 2.4695e-02, -7.76e-03, 1.395e-03, -1.1e-04),
    13: (0.0077, -6.126e-02, -4.604e-02, 5.06e-02, -3.404e-02, 1.629e-02, -5.61e-03, 1.258e-03, -1.6e-04, 8.43e-06),
    14: (4.3905, -1.718e-02, 3.18e-05, -3.424e-02, 4.3922e-02, -3.399e-02, 1.5858e-02, -4.33e-03, 6.29e-04, -3.7e-05),
    15: (-76.7767, 3.0918e-02, -1.59e-02, 1.464e-03, 1.916e-03, -1.02e-03, 2.4e-04, -3e-05, 2e-06, -5.4e-08),
    16: (0.1587, -6.56e-02, 2.5729e-02, 8.602e-03, -7.02e-03, 1.895e-03, -2.8e-04, 2.33e-05, -1.1e-06, 2.1e-08),
    17: (-14.0489, -3.224e-02, -1.93e-03, 9.06e-03, -4.5e-03, 1.125e-03, -1.6e-04, 1.43e-05, -6.7e-07, 1.31e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11988812B2/example-4")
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
