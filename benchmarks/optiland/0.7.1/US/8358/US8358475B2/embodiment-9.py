"""US8358475B2/embodiment-9: miniature camera lens, 4 elements, 3.27 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.27 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.68403, 0.54, (1.517, 64.2)),  # 1
    (2.69418, 0.05, None),
    (INF, 0.019, None),  # 3: stop
    (2.12584, 0.328, (1.544, 55.9)),
    (-88.1834, 0.855, None),  # 5
    (-1.17512, 0.502, (1.544, 55.9)),
    (-1.27335, 0.07, None),
    (1.36251, 0.738, (1.544, 55.9)),
    (1.1531, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.392, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.63572, -4.54978e-02, 7.29848e-04, 6.97854e-02, -2.6533e-01, 2.95154e-01, -5.40629e-02, -9.33266e-02),
    2: (9.74878, -4.49878e-01, 4.44918e-02, 6.25509e-02, -5.98549e-01, 3.56135e-01, -3.42016e-01, 1.96849e-01),
    4: (6.22917, -4.53377e-01, -1.26575e-01, -3.51265e-02, -9.96662e-01, 6.1972e-01, -5.16978e-01, 5.99524e-01),
    5: (143.55, -5.02167e-02, -4.22006e-01, 6.37723e-01, -9.22868e-01, 3.62632e-01, 2.88549e-01, -2.09722e-01),
    6: (-10.9666, -4.66462e-01, 5.36627e-01, -5.682e-01, 3.99163e-01, -8.48816e-02, 1.17812e-02, -3.45245e-02),
    7: (-0.561783, -1.53705e-01, 2.13619e-01, -1.55871e-01, 1.19689e-01, 9.26172e-03, -4.15562e-02, 1.05233e-02),
    8: (-9.80072, -9.34764e-02, 3.59581e-02, -6.14196e-03, 4.50773e-04, -6.54021e-05, -1.61903e-05, 2.85119e-06),
    9: (-4.07839, -7.9744e-02, 2.5287e-02, -6.5277e-03, 9.36668e-04, -2.56824e-05, -1.22174e-05, 9.24761e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8358475B2/embodiment-9")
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
