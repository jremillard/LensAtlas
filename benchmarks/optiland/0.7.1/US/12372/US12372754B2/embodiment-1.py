"""US12372754B2/embodiment-1: miniature camera lens, 6 elements, 0.55 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.55 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.864, 0.596, (1.804, 46.5)),  # 1
    (1.055, 1.031, None),
    (-2.822, 0.301, (1.544, 56)),
    (4.371, 0.194, None),
    (-4.11, 0.553, (1.661, 20.4)),  # 5
    (-1.278, 0.426, None),
    (INF, 0.002, None),  # 7: stop
    (0.991, 0.483, (1.544, 56)),
    (-0.717, 0.083, None),
    (-0.37, 0.245, (1.661, 20.4)),  # 10
    (-1.044, 0.033, None),
    (0.84, 0.445, (1.544, 56)),
    (6.227, 0.389, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1.5546, -3.65e-02, -3.0788e-03, 5.2414e-04, -8.8869e-03, -1.5042e-04, 0.0, 0.0),
    4: (-9.4965, -6.4188e-03, -3.2724e-03, -1.3766e-01, 3.1552e-02, -1.4494e-04, 0.0, 0.0),
    5: (4.9217, 8.7901e-02, -1.1158e-01, 5.4672e-02, 5.4672e-02, 1.6568e-01, 3.1501e-02, -3.6645e-01),
    6: (-8.4301, -2.18e-01, 3.1888e-01, -1.7723e-01, 1.7963e-01, 1.2743e-01, 2.5264e-01, -6.5487e-01),
    8: (-33.224, 3.6129e+00, -4.0974e+01, 3.0826e+02, -1.5031e+03, 2.6945e+03, -1.3776e+04, 1.7618e+04),
    9: (-7.2118, -4.054e+00, 1.6932e+01, -9.0792e+01, 1.8355e+02, -1.1482e+02, -1.19e+03, 2.923e+03),
    10: (-4.1148, -5.0678e+00, 5.7842e+01, -3.5108e+02, 8.5863e+02, -1.7244e+02, 1.068e+02, 1.4001e+03),
    11: (-6.2746, 1.0163e+00, 6.4101e+00, -2.5724e+01, 2.7314e+01, 2.0168e+01, 2.3754e+02, -2.0027e+02),
    12: (-3.1108, -4.3853e-01, 3.2906e+00, -1.1381e+01, 1.9198e+01, -5.3601e+00, -3.3342e+01, 4.2216e+01),
    13: (-96.476, 2.8679e-01, -8.3672e-01, 2.7184e+00, -2.3493e+00, -7.9629e+00, 8.7772e+00, 7.3375e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372754B2/embodiment-1")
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
