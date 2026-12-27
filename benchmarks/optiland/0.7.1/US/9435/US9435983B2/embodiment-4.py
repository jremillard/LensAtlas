"""US9435983B2/embodiment-4: miniature camera lens, 6 elements, 4.1 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.1 / 1.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.817, 0.802, (1.544, 55.9)),  # 1
    (29.842, 0.035, None),
    (INF, 0.027, None),  # 3: stop
    (3.072, 0.304, (1.639, 23.5)),
    (1.662, 0.288, None),  # 5
    (6.373, 0.658, (1.544, 55.9)),
    (41.578, 0.07, None),
    (15.564, 0.461, (1.639, 23.5)),
    (7.716, 0.273, None),
    (2.385, 0.504, (1.544, 55.9)),  # 10
    (4.04, 0.321, None),
    (3.639, 0.534, (1.544, 55.9)),
    (1.622, 0.35, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.189, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.020413, 1.98e-03, -2.1824e-02, 5.5066e-02, -6.8455e-02, 3.9819e-02, -9.2346e-03, 0.0),
    2: (8.5838, -1.5474e-01, 3.7877e-01, -4.9756e-01, 3.7956e-01, -1.5791e-01, 2.6861e-02, 0.0),
    4: (-40.271, -1.6443e-01, 3.9385e-01, -5.1203e-01, 3.9244e-01, -1.5769e-01, 2.4416e-02, 0.0),
    5: (-12.872, 1.1666e-01, -2.3851e-01, 4.7733e-01, -5.5333e-01, 3.4824e-01, -8.5574e-02, 0.0),
    6: (-37.622, -1.3413e-02, -2.2469e-02, 2.6695e-02, -4.7173e-02, 3.104e-02, -2.5096e-04, 0.0),
    7: (-90.0, -7.4026e-02, 6.7851e-02, -1.0023e-01, -1.0844e-01, 3.021e-01, -2.1076e-01, 4.8768e-02),
    8: (-90.0, -1.3987e-01, 2.3682e-01, -4.3391e-01, 4.0368e-01, -1.669e-01, 2.0973e-02, 0.0),
    9: (-6.3342, -2.0514e-01, 2.6373e-01, -2.9979e-01, 2.1865e-01, -8.0623e-02, 1.1469e-02, 0.0),
    10: (-18.395, -3.6915e-02, 3.1147e-02, -8.2651e-02, 5.1503e-02, -1.7897e-02, 2.7803e-03, 0.0),
    11: (-86.485, -1.3136e-02, 1.3736e-02, -2.6701e-02, 1.111e-02, -1.7318e-03, 8.6846e-05, 0.0),
    12: (-0.56459, -3.6519e-01, 1.9177e-01, -5.8936e-02, 1.3467e-02, -2.2598e-03, 2.3247e-04, -1.0458e-05),
    13: (-1.0924, -2.9045e-01, 1.664e-01, -7.4927e-02, 2.2649e-02, -4.1739e-03, 4.174e-04, -1.7201e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435983B2/embodiment-4")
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
