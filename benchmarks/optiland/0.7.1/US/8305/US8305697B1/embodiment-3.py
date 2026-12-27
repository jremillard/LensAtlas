"""US8305697B1/embodiment-3: miniature camera lens, 5 elements, 4.42 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.42 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.315, None),  # 1: stop
    (1.48942, 0.599, (1.535, 56.3)),
    (8.3333, 0.1, None),
    (20.7772, 0.25, (1.633, 23.4)),
    (4.7776, 0.636, None),  # 5
    (-4.2878, 0.475, (1.614, 25.6)),
    (-48.7652, 0.192, None),
    (-3.8629, 0.808, (1.53, 55.8)),
    (-0.95744, 0.362, None),
    (-5.1323, 0.486, (1.53, 55.8)),  # 10
    (1.7401, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.43316, 2.09826e-01, -1.23877e-01, 1.04158e-01, -6.93311e-02, 5.89462e-02, -3.75258e-02),
    3: (-50.0, -6.82228e-02, 9.00162e-02, -1.49016e-01, 1.92211e-01, -1.37586e-01, 2.53828e-02),
    4: (-90.0, -1.12623e-01, 1.05098e-01, 1.57016e-01, -3.85361e-01, 3.53071e-01, -1.17723e-01),
    5: (-20.0, -2.75709e-02, 1.59078e-01, -1.67069e-01, 4.38014e-01, -5.71577e-01, 3.34992e-01),
    6: (-15.7689, -2.1997e-01, -6.31672e-02, 1.13046e-01, -4.61643e-02, 6.9955e-03, 0.0),
    7: (1.0, -1.39385e-01, -1.29604e-02, 7.39867e-02, -5.04693e-02, 1.49014e-02, 0.0),
    8: (6.03172, -5.62384e-02, 1.5647e-01, -1.70443e-01, 1.31283e-01, -6.49507e-02, 2.04461e-02),
    9: (-2.87618, -9.76664e-02, 1.21991e-01, -7.18762e-02, 2.98528e-02, -1.03365e-02, 1.86022e-03),
    10: (0.777251, 7.95888e-02, -4.6716e-02, 1.04932e-02, -5.29507e-04, -1.07754e-04, 2.79382e-05),
    11: (-10.2762, -2.25045e-02, 6.37743e-03, -3.39644e-03, 8.81307e-04, -1.05585e-04, 4.15334e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-3")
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
