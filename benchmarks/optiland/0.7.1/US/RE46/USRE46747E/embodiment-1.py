"""USRE46747E/embodiment-1: miniature camera lens, 5 elements, 2.85 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.85 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14, None),  # 1: stop
    (1.20344, 0.415, (1.544, 55.9)),
    (4.4314, 0.12, None),
    (4.3333, 0.23, (1.64, 23.3)),
    (1.88112, 0.123, None),  # 5
    (-15.0821, 0.359, (1.544, 55.9)),
    (-1.29946, 0.256, None),
    (-0.79583, 0.262, (1.64, 23.3)),
    (-0.94088, 0.342, None),
    (2.63413, 0.574, (1.544, 55.9)),  # 10
    (1.00437, 0.4, None),
    (INF, 0.1, (1.516, 64.1)),
    (INF, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.103755, 1.24646e-02, 2.60307e-02, -1.3914e-02, 1.99378e-01, -1.10184e+00, 8.5518e-02, 0.0),
    3: (-59.7353, -1.76708e-01, 1.27409e-01, -3.71507e-01, -1.07462e+00, 2.45859e-02, -1.22676e-01, 0.0),
    4: (-62.998, -6.1e-01, 6.33182e-01, -1.67746e+00, 9.26878e-01, -3.52174e-02, 7.84949e-02, 0.0),
    5: (-16.0475, -2.24518e-01, 4.69619e-01, -6.26812e-01, 1.65426e-02, -3.96623e-02, 2.46417e-02, 0.0),
    6: (3.0, -1.39865e-01, 2.35312e-01, 1.03273e+00, -1.12583e+00, -1.70242e+00, 2.93705e+00, -1.818e+00),
    7: (-2.85316, -7.48994e-02, 1.35837e-04, 2.93692e-01, 8.90463e-01, -5.25061e-01, 2.55746e-03, 0.0),
    8: (-3.25701, 1.3978e-01, -7.34782e-01, 1.41788e+00, -1.25174e+00, 1.86592e-01, 3.94098e-01, -4.24467e-01),
    9: (-0.660101, 3.9738e-01, -3.80411e-01, 1.4713e-01, 2.3886e-01, -1.08667e-01, -1.58481e-01, 8.98673e-02),
    10: (-70.0, -2.87804e-01, 9.502e-02, -4.76421e-02, 1.47559e-02, 7.14737e-03, 4.31432e-04, -1.42169e-03),
    11: (-8.28107, -1.16665e-01, 4.81401e-02, -2.20238e-02, 5.86354e-03, -1.17427e-03, 1.34176e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46747E/embodiment-1")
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
