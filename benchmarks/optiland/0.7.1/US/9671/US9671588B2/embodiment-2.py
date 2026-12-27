"""US9671588B2/embodiment-2: miniature camera lens, 6 elements, 3.85 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.85 / 2.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.865, 0.3, (1.639, 23.5)),
    (1.492, 0.125, None),
    (1.946, 0.746, (1.544, 55.9)),
    (-4.338, 0.082, None),  # 5
    (-43.214, 0.257, (1.639, 23.5)),
    (3.089, 0.286, None),
    (4.419, 0.294, (1.639, 23.5)),
    (5.115, 0.576, None),
    (23.394, 0.631, (1.544, 55.9)),  # 10
    (-1.323, 0.05, None),
    (2.113, 0.437, (1.535, 55.7)),
    (0.744, 0.8, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.468, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.95006, -4.8463e-02, 1.7148e-02, -5.39e-03, -3.0618e-03, 0.0, 0.0),
    3: (-1.4696, -7.9417e-02, 3.7001e-02, -1.5693e-02, 0.0, 0.0, 0.0),
    4: (-5.1972, 2.6637e-02, -3.8254e-02, 9.7414e-03, -3.9222e-03, 0.0, 0.0),
    5: (-90.0, -1.8368e-02, -1.7579e-01, 1.6829e-01, -5.1187e-02, 0.0, 0.0),
    6: (18.649, 1.1132e-01, -4.3697e-01, 4.4501e-01, -1.8095e-01, 2.5264e-02, 0.0),
    7: (2.826, -1.1792e-02, -1.2813e-01, 1.211e-01, -4.9657e-02, 6.5309e-03, 0.0),
    8: (-59.209, -8.4909e-02, 5.6241e-02, -9.669e-02, 7.3382e-02, -1.7548e-02, 0.0),
    9: (-18.336, -1.5264e-01, 8.3547e-02, -6.455e-02, 1.3063e-02, 1.6176e-02, -5.6694e-03),
    10: (-3.347, 9.416e-02, -1.2263e-01, 9.9072e-02, -5.3443e-02, 1.5774e-02, -2.0349e-03),
    11: (-8.3516, 4.6088e-02, -8.1544e-02, 7.2034e-02, -2.5383e-02, 3.5764e-03, -1.54e-04),
    12: (-0.26657, -2.4725e-01, 5.4175e-03, 5.1453e-02, -2.0237e-02, 3.0896e-03, -1.7312e-04),
    13: (-3.7283, -1.2284e-01, 4.7993e-02, -1.2048e-02, 1.854e-03, -1.633e-04, 6.2775e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-2")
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
