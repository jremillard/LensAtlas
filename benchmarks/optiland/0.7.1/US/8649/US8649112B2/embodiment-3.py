"""US8649112B2/embodiment-3: miniature camera lens, 5 elements, 4.58 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.58 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.41134, 0.684, (1.603, 60.6)),  # 1
    (11.5899, 0.048, None),
    (INF, 0.05, None),  # 3: stop
    (4.3894, 0.306, (1.64, 23.3)),
    (1.85789, 0.529, None),  # 5
    (-4.2115, 0.36, (1.64, 23.3)),
    (-5.2636, 0.12, None),
    (-1.17522, 0.28, (1.544, 55.9)),
    (-1.42458, 0.05, None),
    (15.0241, 1.4, (1.535, 56.3)),  # 10
    (-93.633, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.466, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.25828, 2.63734e-01, -2.59359e-01, 2.9346e-01, -2.61429e-01, 1.2683e-01, -2.07054e-02),
    2: (-10.0, -4.1355e-02, 4.10118e-02, -5.06806e-02, 8.81505e-02, 4.9927e-02, -1.28206e-01),
    4: (-0.325286, -2.2562e-02, 1.12745e-01, 5.89988e-02, -1.51751e-01, 3.94072e-01, -2.56665e-01),
    5: (-1.0, 5.82522e-02, 1.15136e-01, 3.55626e-02, 3.96682e-02, 2.94559e-01, 1.12872e-01),
    6: (-3.46083, -1.77495e-01, -2.67854e-01, 3.02728e-01, -2.71307e-01, -3.92566e-01, 0.0),
    7: (-11.7939, -1.11976e-01, -6.22061e-02, 7.5951e-02, -7.19154e-02, 3.74298e-02, 0.0),
    8: (-0.296772, 2.36848e-01, 9.7264e-02, -2.40008e-01, 2.89649e-01, -1.6625e-01, 3.73959e-02),
    9: (-6.08398, -4.08674e-02, 1.54135e-01, -1.19623e-01, 6.08073e-02, -2.03556e-02, 2.93456e-03),
    10: (-1.0, -3.46434e-02, -1.00395e-02, 9.30729e-03, -9.9121e-04, -2.05353e-04, 1.434e-05),
    11: (-1.0, -3.94984e-02, 1.09812e-02, -5.84422e-03, 1.38137e-03, -1.75441e-04, 9.59097e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649112B2/embodiment-3")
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
