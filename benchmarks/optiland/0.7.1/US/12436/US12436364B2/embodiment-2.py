"""US12436364B2/embodiment-2: telephoto lens, 4 elements, 16.32 mm, f/2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 16.32 / 2.58

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.261, None),  # 1: stop
    (15.0695, 1.388, (1.517, 64.2)),
    (-20.6539, 0.065, None),
    (3.9716, 1.169, (1.544, 56)),
    (7.0671, 0.09, None),  # 5
    (5.5093, 0.685, (1.587, 28.3)),
    (2.4269, 1.194, None),
    (10.3443, 0.476, (1.544, 56)),
    (24.6416, 0.59, None),
    (INF, 0.352, None),  # 10
    (INF, 12.912, (1.516, 64.1)),
    (INF, 0.51, None),
    (INF, 0.21, (1.516, 64.1)),
    (INF, 0.435, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    2: (6.67259, 1.793497e-04, -1.506447e-04, -4.060574e-08, 6.850996e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (14.6129, -1.421548e-03, -1.502244e-05, 3.460925e-06, 6.260452e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.71459, 2.928751e-03, 1.997482e-04, -5.224863e-05, 2.286471e-05, -6.556491e-06, 6.198951e-07, -1.879197e-08, 0.0, 0.0, 0.0),
    5: (-1.35641, 2.922826e-02, -2.426321e-02, 1.474054e-02, -5.742734e-03, 1.489864e-03, -2.735211e-04, 3.552207e-05, -3.070094e-06, 1.552949e-07, -3.407528e-09),
    6: (-1.58278, 2.790666e-02, -3.205676e-02, 1.777836e-02, -6.393555e-03, 1.443132e-03, -1.805665e-04, 6.601817e-06, 1.236821e-06, -1.684395e-07, 6.489548e-09),
    7: (0.0, 5.641509e-04, -1.819255e-02, 7.485294e-03, -2.503778e-03, 5.249888e-04, -9.816645e-06, -2.114512e-05, 4.229622e-06, -2.721602e-07, 0.0),
    8: (0.0, 2.183794e-02, -5.72406e-03, 2.551878e-04, 3.420866e-04, -4.456056e-04, 2.261572e-04, -5.514973e-05, 6.70884e-06, -3.340838e-07, 0.0),
    9: (0.0, 1.77539e-02, -2.899173e-03, -3.426986e-04, 4.70418e-04, -4.451055e-04, 2.189879e-04, -5.491709e-05, 6.979302e-06, -3.640456e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436364B2/embodiment-2")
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
