"""US10073251B2/embodiment-8: miniature camera lens, 6 elements, 3.51 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.51 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.086, None),  # 1: stop
    (2.871, 0.484, (1.61, 57.9)),
    (-11.621, 0.057, None),
    (-21.272, 0.2, (1.671, 19.5)),
    (77.898, 0.522, None),  # 5
    (190.603, 0.245, (1.671, 19.5)),
    (5.506, 0.066, None),
    (-8.805, 0.877, (1.544, 55.9)),
    (-4.721, 0.032, None),
    (1.842, 0.388, (1.544, 55.9)),  # 10
    (11.571, 0.518, None),
    (1.863, 0.37, (1.544, 55.9)),
    (0.91, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.263, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.4094, -2.644e-02, -1.726e-02, -5.1293e-02, 7.2763e-02, -4.6398e-02, -4.7593e-03, 0.0),
    3: (46.894, -1.4218e-01, 2.3701e-01, -2.8125e-01, 1.4577e-01, -8.1082e-02, 1.7923e-02, 0.0),
    4: (17.948, -1.7111e-01, 4.0891e-01, -4.9269e-01, 2.2359e-01, -6.7685e-02, -3.5625e-02, 0.0),
    5: (-90.0, -1.1567e-01, 1.6032e-01, -2.036e-01, 4.5728e-02, -1.3027e-02, 0.0, 0.0),
    6: (90.0, -3.3149e-01, 1.15e-01, 4.036e-02, -1.9002e-02, 0.0, 0.0, 0.0),
    7: (13.906, -2.5562e-01, 6.6032e-02, 1.7449e-01, -2.9576e-01, 2.6339e-01, -1.1528e-01, 1.8698e-02),
    8: (-46.719, 3.9652e-02, 9.4841e-04, -4.0234e-02, 3.2568e-02, -7.1785e-03, 0.0, 0.0),
    9: (6.9324, -3.119e-01, 4.1072e-01, -3.2277e-01, 1.5704e-01, -4.5028e-02, 5.9616e-03, 0.0),
    10: (-13.25, 1.3878e-01, -1.5304e-01, 6.2262e-02, -1.6259e-02, 1.1439e-03, 1.925e-04, 0.0),
    11: (10.275, 3.4791e-01, -4.2095e-01, 2.6229e-01, -1.0612e-01, 2.6145e-02, -3.4465e-03, 1.8441e-04),
    12: (-0.46558, -3.6756e-01, 2.012e-01, -1.0463e-01, 4.025e-02, -9.4249e-03, 1.2022e-03, -6.5139e-05),
    13: (-3.2789, -1.8072e-01, 1.0831e-01, -4.71e-02, 1.3186e-02, -2.1851e-03, 1.9357e-04, -7.0721e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073251B2/embodiment-8")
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
