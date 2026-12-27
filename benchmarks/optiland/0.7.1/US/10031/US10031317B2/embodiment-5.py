"""US10031317B2/embodiment-5: miniature camera lens, 3 elements, 3.71 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.71 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.295, None),  # 1: stop
    (1.045, 0.527, (1.544, 55.9)),
    (-6.397, 0.08, None),
    (-10.94, 0.765, (1.639, 23.5)),
    (1.54, 0.468, None),  # 5
    (-1.778, 0.905, (1.583, 30.2)),
    (-2.384, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.571, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.86676, 4.9625e-02, 2.942e-01, -9.5789e-01, 1.7697e+00, -1.1649e+00, 0.0),
    3: (-9.2674, 9.1615e-02, -1.0048e-02, -2.7309e-01, 8.443e-01, -9.4767e-01, 0.0),
    4: (90.0, 8.4067e-02, 3.1589e-02, -4.1253e-01, 1.0444e+00, -1.1491e+00, 0.0),
    5: (-90.0, 2.5904e+00, -2.1869e+01, 1.4757e+02, -5.8822e+02, 1.2667e+03, -1.0836e+03),
    6: (5.0852, -1.8619e-01, -6.6358e-01, 3.8243e+00, -1.1742e+01, 5.1203e+00, 2.6862e+01),
    7: (-0.057943, -5.6141e-02, -3.8961e-01, 1.0387e+00, -1.5453e+00, 1.1266e+00, -3.269e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10031317B2/embodiment-5")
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
