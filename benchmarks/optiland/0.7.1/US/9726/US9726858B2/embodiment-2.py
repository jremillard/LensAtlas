"""US9726858B2/embodiment-2: miniature camera lens, 6 elements, 6.08 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.08 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.536, None),  # 1: stop
    (1.361, 0.784, (1.544, 55.9)),
    (-11.386, 0.046, None),
    (9.181, 0.24, (1.639, 23.5)),
    (1.948, 0.397, None),  # 5
    (102.146, 0.24, (1.544, 55.9)),
    (4.228, 0.287, None),
    (4.458, 0.23, (1.639, 23.5)),
    (3.557, 0.984, None),
    (-7.525, 0.551, (1.639, 23.5)),  # 10
    (-2.453, 0.177, None),
    (-1.583, 0.261, (1.544, 55.9)),
    (-6.198, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.486, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.12171, 1.5322e-02, -1.0098e-02, 4.0678e-02, -4.9307e-02, 2.6221e-02, 0.0),
    3: (-18.953, 8.201e-04, 1.0959e-01, -1.758e-01, 1.95e-01, -8.9096e-02, 0.0),
    4: (-41.584, -1.201e-01, 3.3875e-01, -3.3622e-01, 3.1476e-01, -1.8498e-01, 0.0),
    5: (1.2058, -1.1796e-01, 4.7479e-01, -4.595e-01, 1.0178e+00, -6.371e-01, 0.0),
    6: (0.00000000000055422, 9.2303e-02, 1.5357e-01, 3.5288e-02, 2.1752e-02, -1.206e-01, 0.0),
    7: (17.369, 1.2289e-01, 1.7618e-01, -2.9343e-01, 4.6628e-01, -3.7229e-01, 0.0),
    8: (8.0249, 7.572e-03, 3.9418e-03, -6.6134e-04, -3.8605e-04, -4.2392e-04, 0.0),
    9: (5.0826, 4.8864e-03, 2.2836e-03, -2.2344e-03, -4.6105e-03, 0.0, 0.0),
    10: (22.816, 5.2455e-02, -1.2326e-01, 8.0491e-02, -2.985e-02, 5.8933e-03, -1.0186e-04),
    11: (-20.21, 6.5782e-03, -1.2744e-01, 9.4986e-02, -3.5963e-02, 5.7529e-03, 3.9104e-06),
    12: (-12.672, -3.4674e-01, 3.4643e-01, -1.6999e-01, 4.1233e-02, -3.8048e-03, 7.3339e-06),
    13: (2.4593, -2.4388e-01, 2.5869e-01, -1.3152e-01, 3.6169e-02, -5.3744e-03, 3.4372e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726858B2/embodiment-2")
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
