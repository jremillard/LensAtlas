"""US11567299B2/embodiment-5: miniature camera lens, 7 elements, 6.155 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.155 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.475, None),  # 1: stop
    (5.77634861, 0.444, (2.001, 29.13)),
    (146.2510336, 0.05, None),
    (-74.39855163, 0.2, (1.583, 30.2)),
    (6.01802513, 0.563, None),  # 5
    (55.41525935, 0.2, (1.661, 20.4)),
    (15.53253787, 0.056, None),
    (15.26702094, 1.559, (1.565, 58)),
    (-6.856939129, 1.09, None),
    (-3.975311795, 1.226, (1.565, 58)),  # 10
    (-2.549652024, 0.05, None),
    (-5.173401379, 0.441, (1.661, 20.4)),
    (-5.364561431, 0.261, None),
    (6.913443747, 1.672, (1.661, 20.4)),
    (2.956751638, 1.0, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.714, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.02897065, -1.385427e-03, -3.601412e-04, 1.262167e-04, 1.686048e-05),
    3: (50.0, 5.120093e-03, 4.277908e-04, -5.879816e-05, 3.422139e-05),
    4: (50.0, 1.69833e-02, -1.43208e-03, 1.63649e-04, -2.180662e-05),
    5: (0.04212522, 5.106749e-03, -2.799867e-03, 4.561104e-04, -6.278586e-05),
    6: (-50.0, -1.018539e-02, 1.643553e-03, -2.198462e-04, -1.611634e-05),
    7: (-4.76929, -3.400065e-03, 3.598361e-04, 6.914823e-05, -8.782517e-06),
    8: (-5.535137, 3.633608e-03, -1.957151e-03, 3.71146e-04, -2.730489e-05),
    9: (1.507675, -2.379723e-03, -6.714145e-06, -8.668886e-05, 9.398548e-06),
    10: (0.3715683, -1.096273e-03, -1.481086e-04, 5.092421e-05, 2.588285e-06),
    11: (-1.423194, 6.684816e-04, -1.109912e-04, -3.460346e-05, 1.914197e-06),
    12: (1.264969, 9.439227e-03, -3.919262e-04, -2.715683e-06, 3.58155e-07),
    13: (0.9404701, 7.977003e-04, 1.16028e-04, 4.754389e-06, -9.742978e-08),
    14: (-50.0, -7.352762e-03, -6.052863e-04, 8.557093e-05, -2.965355e-06),
    15: (-6.060198, -4.232468e-03, 1.390499e-04, -2.724071e-06, 9.552118e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11567299B2/embodiment-5")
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
