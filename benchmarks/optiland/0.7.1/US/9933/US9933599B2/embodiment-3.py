"""US9933599B2/embodiment-3: miniature camera lens, 5 elements, 3.307 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.307 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.284757, None),  # 1: stop
    (1.57756, 0.467092, (1.565, 58)),
    (4.65171, 0.503225, None),
    (-3.49374, 0.2, (1.65, 21.4)),
    (-3.77928, 0.05, None),  # 5
    (20.91063, 0.20003, (1.65, 21.4)),
    (71.25533, 0.162829, None),
    (-1.91443, 0.815285, (1.565, 58)),
    (-0.81537, 0.05, None),
    (4.26004, 0.465976, (1.583, 30.2)),  # 10
    (0.91754, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.835563, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.242942, 3.94086e-03, 6.31445e-02, -1.24703e-01, 6.7518e-02, 7.68823e-02, -9.91888e-02),
    3: (7.435617, -7.66967e-03, -4.83239e-02, 2.24119e-02, -1.22163e-02, -7.73688e-02, 2.92936e-02),
    4: (4.258592, -1.32467e-01, 6.1005e-02, -3.08459e-02, -6.74288e-02, -4.13438e-02, 1.17991e-01),
    5: (6.963706, -1.03803e-01, 9.1569e-02, 2.16358e-02, -8.312e-02, -2.37176e-02, 3.20691e-02),
    6: (-39.722548, -9.51757e-02, -4.55078e-02, -8.99712e-02, 8.25352e-02, -8.22861e-02, -1.05292e-02),
    7: (-50.0, -3.9346e-02, -3.30916e-02, -8.50137e-03, -7.02503e-03, -2.06791e-03, 1.59457e-02),
    8: (-1.593572, 3.11314e-02, 8.37186e-02, -2.59145e-02, -1.41505e-02, 1.38878e-02, -3.4548e-03),
    9: (-3.517545, -8.51546e-02, 2.2314e-03, 2.13522e-02, 6.06075e-04, -2.77064e-03, 5.79091e-04),
    10: (6.428681, -1.31708e-01, -1.13668e-02, 7.11325e-03, -3.48381e-04, -1.79266e-04, -6.29502e-04),
    11: (-6.762979, -7.98348e-02, 1.75843e-02, -3.52826e-03, 6.9671e-05, 7.67532e-05, -1.57027e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9933599B2/embodiment-3")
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
