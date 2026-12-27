"""US8451545B2/embodiment-3: miniature camera lens, 5 elements, 4.63 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.63 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.729133, 0.54, (1.514, 56.8)),  # 1
    (16.442005, 0.037, None),
    (INF, 0.08, None),  # 3: stop
    (3.265483, 0.286, (1.634, 23.8)),
    (1.760378, 0.459, None),  # 5
    (25.055158, 0.43, (1.535, 56.3)),
    (-8.400486, 0.62, None),
    (-8.665761, 1.189, (1.535, 56.3)),
    (-0.781227, 0.179, None),
    (-1.06701, 0.317, (1.535, 56.3)),  # 10
    (1.825101, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.862415, -1.32469e-02, 5.96622e-04, 3.43119e-02, -7.43163e-02, 7.09845e-02, -7.90063e-03),
    2: (4.92768, -5.46509e-02, 1.24935e-01, 1.21815e-01, -2.35931e-01, -4.36056e-01, 8.4229e-01),
    4: (1.346, -2.06564e-01, 3.23767e-01, -1.6561e-01, -3.21635e-01, 4.46849e-01, -3.78951e-02),
    5: (2.07884, -2.11683e-01, 2.06871e-01, -2.09521e-01, 3.68795e-02, -2.03284e-02, 2.30111e-02),
    6: (-1.0, -7.40763e-02, 6.85553e-03, 5.65525e-02, -3.50523e-02, 1.98654e-02, -4.6046e-03),
    7: (0.970317, -8.43509e-02, 1.71453e-02, -7.09585e-03, 1.30637e-02, 1.22518e-03, 5.57775e-05),
    8: (28.0474, -9.65149e-02, 2.19445e-02, -2.08034e-02, -1.32114e-04, 1.02925e-03, 4.95682e-05),
    9: (-3.95144, -7.62173e-02, 3.11453e-02, -1.2714e-02, 7.65809e-04, 4.85576e-04, -2.40731e-05),
    10: (-10.372, -4.05754e-02, 3.18238e-03, 1.71228e-03, -2.15933e-04, 9.12582e-06, -1.12356e-06),
    11: (-10.2215, -3.56613e-02, 5.43527e-03, -8.11033e-04, 2.83883e-05, 5.43234e-06, -2.92508e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-3")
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
