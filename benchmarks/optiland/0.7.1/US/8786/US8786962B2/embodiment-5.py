"""US8786962B2/embodiment-5: miniature camera lens, 5 elements, 3.6 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.6 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.095, None),  # 1: stop
    (1.9215, 0.479, (1.566, 61.1)),
    (-87.7193, 0.224, None),
    (-94.3396, 0.24, (1.65, 21.4)),
    (4.2541, 0.168, None),  # 5
    (6.4926, 0.326, (1.544, 55.9)),
    (-4.9013, 0.417, None),
    (-0.84169, 0.28, (1.64, 23.3)),
    (-1.02266, 0.122, None),
    (2.22717, 1.044, (1.544, 55.9)),  # 10
    (1.47932, 0.6, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.49453, -3.64775e-02, -4.26996e-03, -1.98389e-01, 1.99116e-01, -1.68728e-01, 1.00149e-02, 0.0),
    3: (-90.0, -1.66807e-01, 3.06798e-02, -1.07392e-01, 6.70951e-02, 2.1749e-02, -1.34464e-02, 0.0),
    4: (-90.0, -2.61255e-01, 4.46777e-01, -3.70153e-01, 2.61124e-01, 4.32571e-03, -5.59788e-02, 0.0),
    5: (-90.0, -1.78683e-01, 3.03241e-01, -1.83601e-01, 5.53974e-02, 4.87838e-04, 5.49606e-03, 0.0),
    6: (-90.0, -1.77119e-01, -8.88095e-02, 2.06959e-01, 4.67993e-02, -2.2755e-01, 3.04753e-01, -1.60392e-01),
    7: (0.430356, -4.88543e-02, -1.46444e-01, 1.29787e-01, 5.6983e-02, -2.01859e-02, -1.98795e-03, 0.0),
    8: (-2.88181, 1.17057e-01, -4.16211e-01, 4.52866e-01, -1.78554e-01, -1.84328e-02, 4.96184e-03, -4.12597e-03),
    9: (-0.705426, 2.04396e-01, -1.22353e-01, 4.248e-02, 5.56085e-02, -2.2038e-02, -2.47299e-02, 1.38065e-02),
    10: (-24.6169, -1.46016e-01, 4.54654e-02, -1.56447e-02, 2.74964e-03, 8.66152e-04, -5.56226e-05, -5.24432e-05),
    11: (-8.11184, -5.82103e-02, 1.93389e-02, -6.54035e-03, 1.34373e-03, -1.53336e-04, 7.16877e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8786962B2/embodiment-5")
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
