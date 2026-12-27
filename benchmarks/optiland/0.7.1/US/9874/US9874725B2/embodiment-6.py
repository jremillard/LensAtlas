"""US9874725B2/embodiment-6: miniature camera lens, 7 elements, 7.952 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.952 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.15378017, 0.46, (1.565, 58)),  # 1
    (-6.091922268, 0.696, None),
    (INF, -0.646, None),  # 3: stop
    (4.85331991, 0.618, (1.565, 58)),
    (6.422358142, 1.537, None),  # 5
    (-8.637723324, 0.228, (1.661, 20.4)),
    (-11.96251285, 0.05, None),
    (22.93449667, 1.683, (1.565, 58)),
    (41.47044564, 0.916, None),
    (-12.74945819, 0.509, (1.565, 58)),  # 10
    (-4.832327846, 0.05, None),
    (27.5195136, 1.799, (1.565, 58)),
    (-7.255521939, 1.371, None),
    (-4.356697444, 0.945, (1.55, 56.5)),
    (9.335709103, 0.5, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.841, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.678348, 2.039771e-03, 5.626988e-05, 1.331501e-06, 2.864577e-07),
    2: (-18.77086, -9.611379e-04, 2.952978e-04, -1.797974e-05, 1.039124e-06),
    4: (0.1093902, -1.757248e-03, 1.94715e-04, -2.012071e-05, 1.736851e-06),
    5: (-26.07686, -7.062438e-04, -1.361494e-04, 9.77706e-06, -8.849694e-07),
    6: (-4.974165, -2.939785e-03, -3.176921e-04, 7.205189e-06, -3.753394e-06),
    7: (-50.0, 6.312656e-04, 2.13693e-04, -6.167955e-05, 2.77674e-06),
    8: (-50.0, 2.382208e-03, -3.018008e-05, 4.249217e-07, 5.531796e-08),
    9: (50.0, -4.061244e-03, -3.501397e-05, -8.151228e-06, 6.774486e-07),
    10: (-7.644132, 1.715322e-03, -2.728071e-04, -1.222845e-05, 3.553203e-07),
    11: (-1.647013, 2.332511e-03, -4.061218e-05, -1.195045e-05, 1.299701e-06),
    12: (36.0839, -1.437148e-03, -6.881864e-05, 2.561658e-06, -3.340028e-07),
    13: (-0.7412981, -5.602721e-04, -5.071668e-05, -3.247016e-06, 3.426015e-08),
    14: (-0.3249252, -1.438665e-03, 2.829296e-05, 2.993982e-06, 7.2464e-08),
    15: (-21.78105, -1.43634e-03, 2.04689e-05, 1.10332e-07, -6.774976e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9874725B2/embodiment-6")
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
