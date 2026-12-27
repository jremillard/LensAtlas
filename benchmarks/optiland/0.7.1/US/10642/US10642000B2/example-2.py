"""US10642000B2/example-2: miniature camera lens, 6 elements, 2.31 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.31 / 2.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.5609, 0.436, (1.5439, 55.95)),  # 1: stop
    (5.06221, 0.367, None),
    (-7.88884, 0.38, (1.5439, 55.95)),
    (-3.90747, -0.01, None),
    (-33.73262, 0.508, (1.5439, 55.95)),  # 5
    (-3.0487, 0.076, None),
    (3.08079, 0.268, (1.6448, 22.44)),
    (2.43726, 0.116, None),
    (-11.36811, 1.32, (1.5352, 56.12)),
    (-0.79014, 0.066, None),  # 10
    (2.49374, 0.55, (1.615, 25.92)),
    (0.71293, 0.69, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.442, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (194.99, 1.171e-01, -3.072e-02, -1.7451e-03, 1.3702e-02, -1.4561e-02, 6.7712e-03, -1.4756e-03),
    2: (20.688, 1.738e-01, 7.2233e-02, -3.5467e-01, 5.0427e-01, -4.6732e-01, 1.0324e-01, 4.2441e-02),
    3: (13.135, 4.4499e-03, -6.8791e-02, 1.7519e-02, 7.2647e-02, 7.9966e-02, 7.6599e-02, -2.0719e-01),
    4: (-31.438, -1.3182e-02, 3.6309e-02, -2.3359e-01, -2.86e-01, 3.9538e+00, 1.6414e+01, -4.8301e+01),
    5: (0.0, -1.8912e-02, -2.568e-01, 6.7039e-02, 2.9072e-01, -2.6442e-01, -5.1332e-01, 5.5923e+00),
    6: (6.5918, -6.0388e-01, 1.2558e+00, -2.6341e+00, 2.9708e+00, -1.4929e+00, -3.8415e-03, 2.9478e-01),
    7: (5.07, -7.056e-01, 1.0085e+00, -1.816e+00, 2.1248e+00, -1.0799e+00, 1.8865e-01, -7.6606e-02),
    8: (-13.155, -5.3367e-02, -1.6006e-01, 4.2942e-01, -5.3717e-01, 3.1689e-01, -6.8439e-02, -2.9578e-03),
    9: (39.694, 1.3801e-01, -1.9539e-01, 3.1465e-01, -3.623e-01, 2.0634e-01, -4.3831e-02, 3.2581e-04),
    10: (-1.9244, 8.0159e-02, -2.8168e-01, 3.1808e-01, -2.1615e-01, 8.4997e-02, -1.3625e-02, 3.1478e-04),
    11: (-46.34, -2.9422e-02, -1.8708e-01, 1.9923e-01, -1.1269e-01, 3.3557e-02, -4.9184e-03, 3.274e-04),
    12: (-4.2297, -1.0729e-01, 3.975e-02, -6.9389e-03, -1.1954e-03, 7.6501e-04, -1.3206e-04, 8.1509e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10642000B2/example-2")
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
