"""US10520705B2/embodiment-9: miniature camera lens, 6 elements, 4.77 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.77 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.497, None),  # 1: stop
    (1.668, 0.839, (1.545, 56.1)),
    (7.494, 0.105, None),
    (-48.987, 0.25, (1.669, 19.5)),
    (6.414, 0.343, None),  # 5
    (6.263, 0.293, (1.614, 26)),
    (6.332, 0.345, None),
    (-37.379, 0.29, (1.584, 28.2)),
    (-38.813, 0.432, None),
    (2.715, 0.497, (1.534, 55.9)),  # 10
    (9.076, -0.5, None),
    (INF, 0.958, None),
    (7.27, 0.357, (1.544, 56)),
    (1.802, 0.324, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.44812, 7.0876e-03, 1.7635e-02, -2.7383e-02, 2.2684e-02, -8.5954e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-11.985, -6.6945e-02, 5.1063e-02, -2.8547e-02, 1.0449e-02, -3.3957e-03, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -8.0385e-02, 1.9258e-01, -1.4823e-01, 6.1367e-02, -8.3163e-04, -3.4316e-03, 0.0, 0.0, 0.0),
    5: (16.218, -4.1047e-02, 1.9905e-01, -1.9571e-01, 1.6709e-01, -1.0176e-01, 4.3023e-02, 0.0, 0.0, 0.0),
    6: (13.631, -1.3558e-01, 1.092e-02, -6.5726e-03, -1.727e-02, -1.5769e-02, 1.5352e-02, 0.0, 0.0, 0.0),
    7: (0.0, -1.2477e-01, 6.574e-02, -1.0476e-01, 8.7754e-02, -5.8647e-02, 1.8421e-02, 0.0, 0.0, 0.0),
    8: (-90.0, -1.3625e-01, 3.9642e-02, 7.0178e-02, -8.9176e-02, 3.9858e-02, -6.7309e-03, 0.0, 0.0, 0.0),
    9: (0.0, -1.8829e-01, 9.3424e-02, -3.8786e-02, 4.2605e-02, -2.4922e-02, 6.1545e-03, -5.5172e-04, 0.0, 0.0),
    10: (-1.0, -1.5013e-02, -8.8168e-02, 4.3154e-02, -4.6367e-03, -3.5808e-03, 1.7457e-03, -3.4979e-04, 3.4332e-05, -1.355e-06),
    11: (10.14, 1.0147e-01, -1.4711e-01, 6.4701e-02, -1.006e-02, -1.7872e-03, 1.0707e-03, -2.0051e-04, 1.7966e-05, -6.4679e-07),
    13: (-90.0, -1.6528e-01, 3.1371e-04, 4.6849e-02, -2.2523e-02, 5.1829e-03, -6.7567e-04, 5.064e-05, -2.0146e-06, 3.233e-08),
    14: (-11.389, -7.467e-02, -2.9177e-02, 4.0615e-02, -1.7762e-02, 4.2529e-03, -6.159e-04, 5.3912e-05, -2.6245e-06, 5.4454e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10520705B2/embodiment-9")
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
