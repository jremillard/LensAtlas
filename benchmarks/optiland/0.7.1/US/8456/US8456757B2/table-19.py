"""US8456757B2/table-19: miniature camera lens, 5 elements, 4.41 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.41 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.5861, 0.693, (1.544, 55.9)),  # 1
    (-8.2365, 0.032, None),
    (INF, 0.071, None),  # 3: stop
    (-7.5373, 0.28, (1.634, 23.8)),
    (2.92977, 0.281, None),  # 5
    (3.2489, 0.291, (1.634, 23.8)),
    (4.0385, 0.464, None),
    (-3.5296, 0.907, (1.544, 55.9)),
    (-1.09498, 0.474, None),
    (-1.064, 0.35, (1.544, 55.9)),  # 10
    (-5.32, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.386, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.718808, 1.45322e-02, 1.11999e-02, -3.50932e-02, 3.93309e-02, -2.4668e-02, 0.0),
    2: (-1.0, 8.23012e-02, -9.44761e-02, 9.03704e-02, -9.53522e-02, 3.6686e-02, 0.0),
    4: (1.2807, 1.73026e-01, -1.54764e-01, 1.77281e-01, -1.28798e-01, 4.09818e-02, 0.0),
    5: (-19.0457, 1.62357e-01, -7.32961e-02, 6.412e-02, 3.95562e-02, -2.93494e-02, 0.0),
    6: (-53.4729, 1.18653e-02, -1.81555e-01, 1.0335e-01, -2.80814e-03, 0.0, 0.0),
    7: (-53.4581, -2.31967e-02, -3.45827e-02, -3.00952e-02, 3.0342e-02, 1.64141e-02, -6.05809e-03),
    8: (4.08788, -1.0407e-01, 5.35623e-02, 1.85905e-02, -2.40069e-02, -2.27144e-03, 6.19676e-03),
    9: (-0.790759, 4.74265e-02, -2.52696e-02, 3.92005e-02, -1.00443e-02, -5.25842e-04, 1.35472e-04),
    10: (-1.67694, 1.14871e-01, -3.7649e-02, 6.34757e-03, -7.40747e-04, 2.97786e-05, 1.26745e-06),
    11: (-1.0, 4.09053e-02, -2.27063e-02, 4.14248e-03, -3.05237e-04, -2.45811e-05, 2.22362e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8456757B2/table-19")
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
