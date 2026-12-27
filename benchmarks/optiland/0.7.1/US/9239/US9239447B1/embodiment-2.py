"""US9239447B1/embodiment-2: miniature camera lens, 6 elements, 3.98 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.98 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.292, None),  # 1: stop
    (1.496, 0.617, (1.535, 55.7)),
    (-54.298, 0.05, None),
    (12.529, 0.24, (1.639, 23.5)),
    (2.516, 0.685, None),  # 5
    (4.319, 0.251, (1.639, 23.5)),
    (3.784, 0.245, None),
    (-5.854, 0.496, (1.544, 55.9)),
    (-8.311, 0.04, None),
    (7.409, 0.308, (1.535, 55.7)),  # 10
    (9.136, 0.04, None),
    (1.457, 0.767, (1.535, 55.7)),
    (1.306, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.353, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.014407, 5.0801e-03, 1.4747e-03, 2.6373e-02, -6.4353e-02, 8.7012e-02, -4.8978e-02, -1.0405e-04),
    3: (-1.0, 4.6287e-03, 5.616e-02, -3.9196e-02, -7.5029e-02, 5.2762e-02, -1.6556e-02, 3.8942e-04),
    4: (3.0, -3.7512e-02, 1.1372e-01, -8.5928e-02, -9.6609e-02, 9.9823e-02, -1.6664e-02, -5.3943e-04),
    5: (-11.013, 6.8583e-02, 6.6117e-02, -1.1675e-01, 2.4266e-01, -3.0976e-01, 1.9883e-01, -3.9968e-04),
    6: (3.0, -1.2159e-01, -4.5603e-02, 1.5637e-01, -2.5202e-01, 1.681e-01, -4.0399e-02, -2.6875e-03),
    7: (-19.597, -3.9401e-02, -2.1806e-01, 4.6308e-01, -5.4856e-01, 3.6961e-01, -1.3196e-01, 1.9623e-02),
    8: (-19.872, 1.5387e-03, -3.0147e-01, 4.2122e-01, -2.4358e-01, 7.6153e-02, -1.5066e-02, 1.6533e-03),
    9: (2.9413, -4.7618e-01, 4.6516e-01, -3.5261e-01, 2.4524e-01, -1.0697e-01, 2.3787e-02, -2.0834e-03),
    10: (-4.3467, -6.3909e-02, -1.5279e-01, 2.2161e-01, -1.3142e-01, 3.9082e-02, -5.7009e-03, 3.2435e-04),
    11: (-19.164, 2.0035e-01, -3.9777e-01, 2.8064e-01, -1.0728e-01, 2.3318e-02, -2.7291e-03, 1.3482e-04),
    12: (-8.1916, -1.3694e-01, -1.4176e-02, 3.1261e-02, -9.9336e-03, 1.483e-03, -1.1055e-04, 3.3033e-06),
    13: (-4.221, -1.2122e-01, 4.7816e-02, -1.1983e-02, 1.5277e-03, -8.7662e-05, 2.284e-06, -7.8266e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9239447B1/embodiment-2")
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
