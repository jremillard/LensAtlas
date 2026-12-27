"""US9606325B2/embodiment-7: miniature camera lens, 5 elements, 5.19 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.19 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.286, None),  # 1: stop
    (1.571, 0.794, (1.544, 55.9)),
    (-7.905, 0.06, None),
    (5.577, 0.326, (1.639, 23.5)),
    (1.704, 0.394, None),  # 5
    (-3.04, 0.277, (1.64, 23.3)),
    (-4.551, 0.729, None),
    (-7.804, 0.76, (1.583, 30.2)),
    (-2.722, 0.569, None),
    (-79.167, 0.314, (1.544, 55.9)),  # 10
    (2.706, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.29462, 9.3719e-03, 1.1123e-02, -2.2619e-02, 2.5424e-02, -1.0176e-02, 0.0),
    3: (17.833, 8.3209e-02, -1.5755e-01, 2.3013e-01, -1.6511e-01, 3.9827e-02, 0.0),
    4: (-46.416, 3.5535e-02, -1.6121e-01, 3.144e-01, -2.3522e-01, 4.294e-02, 0.0),
    5: (-2.8097, 4.671e-03, 9.3318e-02, -1.5627e-01, 5.1091e-01, -3.5228e-01, 0.0),
    6: (3.0641, 9.6317e-02, 6.512e-03, 3.2855e-02, 2.2029e-01, -1.8834e-01, 0.0),
    7: (13.25, 1.1259e-01, 2.5994e-02, 4.2778e-03, 1.2697e-01, -9.4198e-02, 0.0),
    8: (28.553, -5.5951e-03, -3.4893e-02, 1.248e-02, 1.6843e-03, 2.9596e-04, 0.0),
    9: (-3.8791, -3.6569e-03, -4.8911e-02, 3.0045e-02, -1.0053e-02, 1.4852e-03, 0.0),
    10: (-6.0235, -1.4189e-01, 2.76e-02, 1.4647e-02, -8.3871e-03, 1.1787e-03, 0.0),
    11: (-0.19433, -1.9242e-01, 7.815e-02, -2.4367e-02, 5.3013e-03, -8.1399e-04, 6.1615e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-7")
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
