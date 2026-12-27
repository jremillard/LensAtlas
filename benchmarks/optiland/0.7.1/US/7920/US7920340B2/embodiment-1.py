"""US7920340B2/embodiment-1: miniature camera lens, 4 elements, 6.26 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.26 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.31, None),  # 1: stop
    (1.86996, 0.986, (1.544, 55.9)),
    (-8.3848, 0.05, None),
    (-6.9491, 0.357, (1.632, 23.4)),
    (7.9952, 0.81, None),  # 5
    (-1.79686, 1.656, (1.53, 55.8)),
    (-1.72197, 0.65, None),
    (22.5067, 0.64, (1.53, 55.8)),
    (2.86397, 0.78, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.83, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.266615, 3.22568e-03, -1.7728e-02, 1.86986e-02, -1.62027e-02, 0.0, 0.0, 0.0),
    3: (-151.624, -4.19545e-02, -1.4719e-02, 3.32872e-03, -3.34897e-03, 0.0, 0.0, 0.0),
    4: (-114.659, 2.34538e-02, -4.55841e-03, 7.1529e-03, 1.87828e-03, 0.0, 0.0, 0.0),
    5: (37.5434, 7.334e-02, 9.16553e-03, -9.71964e-03, 2.45689e-02, 0.0, 0.0, 0.0),
    6: (-1.2175, -5.7496e-02, -1.38256e-02, -4.04019e-03, 3.34425e-03, -9.08575e-04, -2.20823e-04, 6.81756e-05),
    7: (-0.804145, 1.50268e-02, -3.51815e-03, 8.23217e-04, 1.11401e-04, 3.01279e-05, -2.93242e-06, -2.4344e-06),
    8: (-2264.37, -2.20145e-02, 3.9353e-03, -1.45084e-04, -1.45051e-05, 4.22885e-07, 1.74396e-07, -1.39109e-08),
    9: (-11.8463, -1.94216e-02, 2.46065e-03, -2.4701e-04, 1.20212e-05, 3.24679e-07, -2.11767e-08, -1.96548e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7920340B2/embodiment-1")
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
