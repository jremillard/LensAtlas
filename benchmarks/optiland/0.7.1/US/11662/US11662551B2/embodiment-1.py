"""US11662551B2/embodiment-1: miniature camera lens, 4 elements, 3.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.84, 1.0, (1.66, 20.4)),  # 1
    (4.54, 0.223, None),
    (INF, 0.454, None),  # 3: stop
    (-5.246, 0.25, (1.66, 20.4)),
    (39.786, -0.139, None),  # 5
    (INF, 0.271, None),
    (-99.846, 0.73, (1.66, 20.4)),
    (-3.192, 0.562, None),
    (1.777, 0.56, (1.614, 26)),
    (1.272, 0.5, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -1.7627e-02, 7.4016e-02, -1.4277e-01, 1.5933e-01, -9.9443e-02, 3.2582e-02, -4.3392e-03, 0.0, 0.0),
    2: (-88.683, 1.1865e-01, -1.8129e-01, 2.9005e-01, -3.5044e-01, 2.7227e-01, -1.1838e-01, 2.124e-02, 0.0, 0.0),
    4: (-1.0, -1.2983e-01, 7.84e-03, 4.5976e-01, -1.8077e+00, 3.1226e+00, -2.8141e+00, 1.2892e+00, -2.3586e-01, 0.0),
    5: (-1.0, -2.2056e-01, 5.1509e-01, -1.2163e+00, 1.7955e+00, -1.8059e+00, 1.2282e+00, -4.9724e-01, 8.8513e-02, 0.0),
    7: (-86.116, -1.4337e-01, 2.4641e-01, -7.2664e-01, 1.8342e+00, -3.5044e+00, 4.181e+00, -2.8989e+00, 1.0775e+00, -1.6738e-01),
    8: (-48.8, -3.3799e-01, 5.4575e-01, -8.9671e-01, 1.151e+00, -1.0342e+00, 6.0579e-01, -2.1513e-01, 4.1731e-02, -3.3905e-03),
    9: (-2.0, -3.5767e-01, 1.8957e-01, -9.3121e-02, 4.1446e-02, -1.2999e-02, 2.6084e-03, -3.1983e-04, 2.1936e-05, -6.4778e-07),
    10: (-2.0, -3.1855e-01, 1.8116e-01, -8.7239e-02, 3.0962e-02, -7.8324e-03, 1.3733e-03, -1.5815e-04, 1.0713e-05, -3.2155e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11662551B2/embodiment-1")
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
