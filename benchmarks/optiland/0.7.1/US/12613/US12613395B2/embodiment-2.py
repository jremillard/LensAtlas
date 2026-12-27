"""US12613395B2/embodiment-2: wide-angle lens, 7 elements, 2.59 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.59 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.9303, 0.7, (1.806, 40.7)),  # 1
    (3.7431, 3.6, None),
    (27.3955, 0.7, (1.619, 63.9)),
    (3.9251, 1.976, None),
    (9.9999, 1.776, (1.821, 24.1)),  # 5
    (-100.0, 0.678, None),
    (INF, 0.13, None),  # 7: stop
    (100.0, 3.783, (1.619, 63.9)),
    (-6.9024, 0.143, None),
    (8.8744, 5.0, (1.619, 63.9)),  # 10
    (-2.1025, 0.005, (1.55, 43.9)),
    (-2.0957, 1.776, (1.821, 24.1)),
    (-6.1742, 0.674, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 3.502, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.02968, 8.00167e-04, -4.39398e-05, 1.23002e-06, -1.63984e-08, 9.03367e-11),
    2: (-0.93048, 1.2815e-03, 6.31859e-05, -5.73831e-06, 4.83682e-08, 9.32418e-09),
    3: (14.3106, 2.31269e-03, -7.58669e-04, 6.70962e-05, -2.63361e-06, 3.93897e-08),
    4: (-0.203877, 8.89687e-03, -1.30195e-03, 2.49327e-04, -3.64936e-05, 2.70274e-06),
    5: (4.1648, 4.44233e-03, 2.70443e-04, -4.45049e-05, 2.57216e-06, 1.17308e-07),
    6: (-99.0, 8.33503e-03, 3.85674e-04, 3.17246e-05, -1.56e-05, 1.77182e-06),
    8: (99.0, 6.4571e-03, 5.99776e-05, -3.05085e-05, 6.42521e-08, 1.65156e-07),
    9: (-1.1676, 8.62677e-05, 4.87066e-05, 1.56383e-05, -3.2972e-06, 1.82946e-07),
    10: (0.510431, -1.34395e-04, 1.23328e-04, -1.00954e-05, 4.24255e-07, -1.78285e-08),
    11: (-0.952313, -5.66412e-03, -2.96659e-03, 8.62589e-04, -7.33884e-05, 2.08225e-06),
    12: (-0.915598, 8.12233e-04, -9.34998e-04, 1.26424e-04, -5.23531e-06, 5.50658e-08),
    13: (-5.57991, -3.55946e-05, 5.05777e-05, -7.72231e-06, 7.38664e-07, -2.01227e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12613395B2/embodiment-2")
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
