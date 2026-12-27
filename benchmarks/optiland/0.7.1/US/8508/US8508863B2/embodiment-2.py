"""US8508863B2/embodiment-2: miniature camera lens, 4 elements, 2.12 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.12 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.157, None),  # 1: stop
    (2.27287, 0.622, (1.544, 55.9)),
    (-3.6729, 0.245, None),
    (-2.32781, 0.25, (1.634, 23.8)),
    (10.9736, 0.135, None),  # 5
    (-3.6344, 0.733, (1.544, 55.9)),
    (-0.77203, 0.05, None),
    (0.8427, 0.346, (1.634, 23.8)),
    (0.51921, 0.6, None),
    (INF, 0.21, (1.516, 64.1)),  # 10
    (INF, 0.355, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.31573e-02, -1.80275e-01, 5.24707e-01, -1.31565e+00, 0.0, 0.0, 0.0),
    3: (-1.40191, -2.31773e-01, -2.27075e-01, 5.67745e-01, -8.71918e-01, 0.0, 0.0, 0.0),
    4: (0.409866, -7.0778e-01, 3.80154e-01, 1.39501e-01, -2.54884e-01, -4.38517e-02, 0.0, 0.0),
    5: (-54.7171, -3.64348e-01, 3.75345e-01, -2.23041e-01, -9.93561e-02, 6.94818e-02, 0.0, 0.0),
    6: (-9.10089, 4.36703e-01, -1.97281e+00, 5.87896e+00, -1.17273e+01, 1.39761e+01, -9.15102e+00, 2.49313e+00),
    7: (-2.94255, -2.09739e-01, 5.07209e-02, 9.50242e-02, -9.04933e-02, -1.2549e-02, 2.61584e-02, 0.0),
    8: (-2.6368, -2.30049e-01, 8.36046e-02, -6.13183e-03, -1.16057e-02, -1.71201e-02, 2.38498e-02, -7.51253e-03),
    9: (-2.66598, -1.7788e-01, 7.59091e-02, 7.3198e-03, -5.47812e-02, 4.25888e-02, -1.40302e-02, 1.69933e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8508863B2/embodiment-2")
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
