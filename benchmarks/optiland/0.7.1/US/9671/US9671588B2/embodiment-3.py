"""US9671588B2/embodiment-3: miniature camera lens, 6 elements, 4 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.234, None),  # 1: stop
    (1.641, 0.364, (1.544, 55.9)),
    (1.533, 0.171, None),
    (2.242, 0.632, (1.592, 60.6)),
    (-4.344, 0.072, None),  # 5
    (-97.807, 0.265, (1.65, 21.5)),
    (3.084, 0.51, None),
    (8.562, 0.31, (1.65, 21.5)),
    (6.735, 0.319, None),
    (-3.775, 0.562, (1.544, 55.9)),  # 10
    (-0.87, 0.05, None),
    (20.329, 0.498, (1.544, 55.9)),
    (0.987, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.33, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.23625, -2.9819e-02, -1.9524e-02, 1.1402e-02, -9.6681e-03, 0.0, 0.0),
    3: (-0.51323, -4.2192e-02, -3.7052e-02, 3.0115e-03, 0.0, 0.0, 0.0),
    4: (-6.3496, 4.4302e-02, -5.3859e-02, -2.694e-02, 2.0339e-02, 0.0, 0.0),
    5: (-85.546, 9.0303e-04, -1.9805e-01, 1.9648e-01, -7.0527e-02, 0.0, 0.0),
    6: (90.0, 1.4707e-01, -4.2318e-01, 4.9123e-01, -2.2873e-01, 2.83e-02, 0.0),
    7: (4.7426, 4.7795e-03, -1.1289e-01, 1.1398e-01, -3.991e-02, -4.5156e-03, 0.0),
    8: (-90.0, -1.1006e-01, 3.7911e-02, -2.511e-02, -3.2822e-02, 1.7673e-02, 0.0),
    9: (-18.336, -2.105e-01, 2.1305e-01, -2.2483e-01, 1.622e-01, -7.9151e-02, 1.718e-02),
    10: (0.41711, -2.7733e-01, 1.4087e-01, 1.967e-01, -2.2965e-01, 8.3773e-02, -1.1045e-02),
    11: (-3.1586, -8.8569e-02, -1.1462e-01, 3.0457e-01, -2.0229e-01, 5.6359e-02, -5.8255e-03),
    12: (3.1571, -2.8139e-02, 1.985e-02, -1.2431e-02, 3.6192e-03, -4.7701e-04, 2.3696e-05),
    13: (-6.1836, -6.34e-02, 2.4929e-02, -6.9183e-03, 1.0336e-03, -8.1559e-05, 2.8318e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9671588B2/embodiment-3")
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
