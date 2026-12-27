"""US8917458B2/embodiment-3: miniature camera lens, 5 elements, 3.41 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.41 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.206, None),  # 1: stop
    (1.76711, 0.497, (1.544, 55.9)),
    (16.1276, 0.186, None),
    (4.7982, 0.255, (1.64, 23.3)),
    (1.995, 0.194, None),  # 5
    (2.64326, 0.266, (1.64, 23.3)),
    (1.78809, 0.095, None),
    (2.85169, 1.546, (1.535, 56.3)),
    (-0.86842, 0.236, None),
    (-4.7569, 0.285, (1.535, 56.3)),  # 10
    (0.91108, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-8.99146, 2.07463e-01, -1.95226e-01, 2.04221e-01, -1.31534e-01, 3.40733e-02, -2.44759e-02),
    3: (-1.0, -2.90378e-02, -7.05418e-03, -4.38447e-02, 6.4738e-02, -8.40712e-02, 1.78456e-03),
    4: (-1.0, -1.28987e-01, -7.93644e-02, 2.62577e-01, -6.9641e-01, 8.26478e-01, -3.8975e-01),
    5: (-3.52967, -5.30984e-02, -7.24302e-02, 1.91323e-01, -4.24136e-01, 3.70307e-01, -1.45054e-01),
    6: (1.96164, -1.98194e-01, -4.86147e-02, 3.02218e-01, -4.16169e-01, 1.51188e-01, -1.12642e-02),
    7: (-7.45875, -1.03896e-01, -5.98577e-02, 1.1641e-01, -7.51796e-02, 4.55399e-02, -9.59723e-03),
    8: (-0.766386, -6.45247e-02, 3.76553e-02, -2.10023e-01, 3.0725e-01, -1.695e-01, 3.27831e-02),
    9: (-4.61622, -1.04995e-01, 1.2607e-01, -1.29933e-01, 6.59514e-02, -1.67417e-02, 1.50576e-03),
    10: (0.904069, -6.95815e-02, -5.68426e-02, 2.77408e-02, -1.08167e-02, -1.92143e-03, 1.87551e-03),
    11: (-6.69453, -9.24872e-02, 3.13517e-02, -1.12843e-02, 2.04843e-03, -1.6744e-04, 1.61338e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-3")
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
