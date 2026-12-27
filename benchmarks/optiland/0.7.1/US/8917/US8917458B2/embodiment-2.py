"""US8917458B2/embodiment-2: miniature camera lens, 5 elements, 3.42 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.42 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.128, None),  # 1: stop
    (1.89005, 0.541, (1.544, 55.9)),
    (-13.7167, 0.254, None),
    (-87.2794, 0.252, (1.64, 23.3)),
    (2.78503, 0.258, None),  # 5
    (3.6648, 0.26, (1.64, 23.3)),
    (2.50925, 0.106, None),
    (3.2823, 1.342, (1.535, 56.3)),
    (-0.8781, 0.248, None),
    (-5.4662, 0.266, (1.535, 56.3)),  # 10
    (0.8722, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.201, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-10.1436, 1.73069e-01, -2.24331e-01, 2.1762e-01, -2.03439e-01, 3.40733e-02, -2.44759e-02),
    3: (-20.0, -3.9618e-02, -7.53668e-02, -3.00099e-02, 5.31381e-02, -8.40712e-02, 1.78455e-03),
    4: (-20.0, -8.89532e-02, -1.26097e-01, 2.9761e-01, -6.76351e-01, 8.26478e-01, -3.8975e-01),
    5: (-5.31024, -5.45072e-02, -6.51947e-02, 1.74491e-01, -4.24951e-01, 3.86413e-01, -1.45054e-01),
    6: (2.31008, -1.78549e-01, -8.76471e-02, 3.11309e-01, -3.94192e-01, 1.64844e-01, -1.12642e-02),
    7: (-11.061, -1.53676e-01, -6.67232e-02, 1.27714e-01, -6.72194e-02, 4.55893e-02, -8.6885e-03),
    8: (-4.41832, -7.32151e-02, 4.71782e-02, -2.09386e-01, 3.05719e-01, -1.71624e-01, 3.35208e-02),
    9: (-4.70049, -7.96726e-02, 1.26542e-01, -1.27743e-01, 6.62485e-02, -1.69256e-02, 1.34786e-03),
    10: (2.99993, -5.21975e-02, -4.71388e-02, 3.47568e-02, -7.64285e-03, -1.68544e-03, 7.6768e-04),
    11: (-6.0693, -9.26162e-02, 3.47504e-02, -1.08258e-02, 1.93406e-03, -2.31866e-04, 2.42015e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8917458B2/embodiment-2")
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
