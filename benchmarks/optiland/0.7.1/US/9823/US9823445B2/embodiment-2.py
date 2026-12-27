"""US9823445B2/embodiment-2: miniature camera lens, 7 elements, 1.06 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.06 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.03, 1.05, (1.589, 61.3)),  # 1
    (2.945, 1.785, None),
    (38.615, 0.7, (1.535, 55.8)),
    (1.371, 1.188, None),
    (-2.305, 0.65, (1.535, 55.8)),  # 5
    (20.0, 0.096, None),
    (2.243, 1.038, (1.583, 30.2)),
    (-2.288, 0.07, None),
    (INF, 0.215, None),  # 9: stop
    (2.777, 0.699, (1.639, 23.5)),  # 10
    (0.578, 0.01, (1.514, 38.8)),
    (0.542, 2.12, (1.535, 55.8)),
    (-2.12, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.481, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (51.973, 7.7033e-04, 6.9409e-04, 0.0, 0.0, 0.0),
    4: (-0.010911, -3.9849e-02, -1.3512e-02, 0.0, 0.0, 0.0),
    5: (-6.6135, -1.8397e-01, 4.8583e-02, 0.0, 0.0, 0.0),
    6: (80.019, -1.3373e-01, 4.0194e-02, 0.0, 0.0, 0.0),
    7: (-1.0174, -3.4727e-02, 7.2045e-03, 0.0, 0.0, 0.0),
    8: (-7.3486, 5.1051e-03, -7.9234e-03, 0.0, 0.0, 0.0),
    10: (0.0067376, -2.2498e-02, -3.9454e-03, 0.0, 0.0, 0.0),
    11: (-0.85285, -5.0621e-01, 6.5673e-01, -7.2263e-01, 4.1633e-01, -1.0131e-01),
    12: (-1.0846, -9.4166e-01, 2.5888e+00, -3.3215e+00, 2.0647e+00, -5.0687e-01),
    13: (-11.732, -1.0554e-01, 1.1353e-01, -7.5761e-02, 2.8205e-02, -4.671e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-2")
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
