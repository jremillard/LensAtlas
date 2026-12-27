"""US9581789B2/embodiment-13: miniature camera lens, 5 elements, 5.58 mm, f/3.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.58 / 3.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.268, 0.678, (1.53, 55.8)),
    (-15.237, 0.158, None),
    (-9.173, 0.313, (1.64, 23.3)),
    (3.069, 0.298, None),  # 5
    (-5.905, 0.436, (1.639, 23.5)),
    (-3.67, 0.045, None),
    (-2.933, 0.539, (1.53, 55.8)),
    (-11.058, 0.828, None),
    (-3.902, 1.2, (1.53, 55.8)),  # 10
    (-11.816, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.165, 2.9161e-01, -2.2545e-01, 2.5696e-01, -1.9087e-01, 9.4414e-02, -2.6504e-02),
    3: (-47.861, -9.4126e-02, 1.3505e-01, -3.0325e-02, -8.0395e-02, 5.1581e-02, -6.0818e-03),
    4: (63.562, -6.1392e-02, 1.7399e-01, 6.0834e-01, -2.5832e+00, 3.4932e+00, -1.6609e+00),
    5: (6.4419, 1.6018e-01, 5.975e-02, 1.3251e+00, -4.9902e+00, 9.4169e+00, -6.0085e+00),
    6: (12.368, -3.2905e-02, 2.2809e-01, -3.4222e-01, 8.3654e-01, -5.8703e-01, 0.0),
    7: (13.261, -3.3753e-01, 1.4567e+00, -3.6661e+00, 4.8207e+00, -2.4979e+00, 0.0),
    8: (5.8492, -1.26e-01, 1.1044e+00, -2.7296e+00, 1.7429e+00, 1.6553e+00, -1.898e+00),
    9: (87.742, 1.7575e-01, 1.8763e-01, -9.5792e-01, 1.1904e+00, -6.684e-01, 1.4473e-01),
    10: (-58.678, -9.7311e-02, 1.0669e-01, -6.8564e-02, -1.3576e-04, -3.2452e-04, 2.8711e-03),
    11: (27.878, -1.5125e-02, -1.1608e-02, 1.7306e-02, -9.1025e-03, 1.9191e-03, -1.1383e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9581789B2/embodiment-13")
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
