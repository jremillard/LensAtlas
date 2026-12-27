"""US8488259B2/embodiment-4: miniature camera lens, 5 elements, 3 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.57898, 0.451, (1.544, 55.9)),  # 1
    (-11.918, -0.006, None),
    (INF, 0.056, None),  # 3: stop
    (45.8921, 0.25, (1.634, 23.8)),
    (4.124, 0.114, None),  # 5
    (INF, 0.208, None),
    (11.9197, 0.307, (1.634, 23.8)),
    (3.3882, -0.045, None),
    (INF, 0.197, None),
    (-3.2112, 0.718, (1.544, 55.9)),  # 10
    (-0.62747, -0.395, None),
    (INF, 0.503, None),
    (-5.954, 0.509, (1.544, 55.9)),
    (0.89136, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-15.4245, 4.02512e-01, -8.61253e-01, 9.6321e-01, -3.94422e-01, -1.04595e+00, 1.04739e+00),
    2: (0.0, -3.38314e-01, 1.11062e+00, -2.40209e+00, 2.99997e+00, -2.52195e+00, 1.49388e+00),
    4: (0.0, -3.59034e-01, 1.53828e+00, -1.93446e+00, -6.39462e-01, 5.45735e+00, -4.51671e+00),
    5: (13.1625, -2.53431e-01, 5.05667e-01, 8.87285e-02, -2.00616e+00, 3.23732e+00, -1.14527e+00),
    7: (0.0, -5.98183e-01, 2.63983e-01, -1.52735e+00, 3.31222e+00, -1.93463e+00, 0.0),
    8: (0.0, -4.24339e-01, 4.92056e-01, -9.1191e-01, 1.17653e+00, -5.66121e-01, 0.0),
    10: (-91.6272, -4.12092e-01, 9.4193e-01, -1.25946e+00, 1.17911e+00, -5.43741e-01, 4.70324e-02),
    11: (-2.81067, -3.4912e-01, 3.77913e-01, -4.67597e-01, 5.23707e-01, -1.82901e-01, 0.0),
    13: (0.0, -1.32404e-01, 8.54605e-02, 1.18747e-02, -5.46705e-02, 3.09203e-02, -5.36876e-03),
    14: (-7.85544, -1.70538e-01, 1.24811e-01, -6.84417e-02, 2.3041e-02, -4.36967e-03, 3.56225e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 10, 5: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8488259B2/embodiment-4")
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
