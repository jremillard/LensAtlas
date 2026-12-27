"""US9042037B2/embodiment-1: miniature camera lens, 4 elements, 2.08 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.08 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.021, None),  # 1: stop
    (1.56, 0.423, (1.535, 55.7)),
    (-100.0, 0.242, None),
    (9.197, 0.276, (1.633, 23.4)),
    (-100.0, 0.113, None),  # 5
    (-1.025, 0.735, (1.535, 55.7)),
    (-0.503, 0.132, None),
    (2.874, 0.379, (1.65, 21.4)),
    (0.583, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.0886, 2.7641e-02, -2.4589e-01, -5.4222e-01, 6.5497e-01, -3.6288e+00, -3.6273e+00, -4.8162e+01),
    3: (99.0, -4.0065e-01, -5.3267e-01, -3.0924e-01, -1.9789e-01, -5.5764e-01, -2.3439e+00, -1.0299e+01),
    4: (-99.0, -4.78e-01, -1.8365e+00, -1.1381e+00, 7.5391e+00, -7.1168e+00, 7.518e-01, 7.3993e+00),
    5: (99.0, 5.1143e-01, -2.2307e+00, 2.3349e+00, 2.0711e-01, -1.2892e+00, -3.6737e-01, 1.7809e-02),
    6: (-1.5651, 9.9174e-01, -9.3559e-01, -1.4095e+00, 3.7084e+00, -2.1111e+00, -2.853e-01, -2.8626e-01),
    7: (-2.6807, -9.0714e-02, -3.9532e-01, 4.9171e-01, -1.1429e-01, 6.9326e-02, -3.0348e-02, 2.4055e-02),
    8: (-17.745, 7.4946e-02, -8.329e-01, 1.1468e+00, -8.508e-01, 3.4089e-01, -7.7688e-02, 5.8719e-03),
    9: (-5.5301, -1.0551e-01, -6.0013e-02, 1.2154e-01, -9.3674e-02, 3.9409e-02, -9.3204e-03, 9.7139e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9042037B2/embodiment-1")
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
