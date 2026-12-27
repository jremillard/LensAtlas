"""US9201216B2/embodiment-6: miniature camera lens, 6 elements, 3.73 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.73 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.041, 0.273, (1.64, 23.3)),  # 1
    (1.632, 0.239, None),
    (INF, -0.174, None),  # 3: stop
    (1.081, 0.474, (1.535, 55.7)),
    (2.726, 0.05, None),  # 5
    (2.02, 0.4, (1.632, 23.4)),
    (1.921, 0.252, None),
    (5.957, 0.379, (1.544, 55.9)),
    (-6.107, 0.546, None),
    (-1.779, 0.272, (1.65, 21.4)),  # 10
    (-4.174, 0.165, None),
    (1.515, 1.07, (1.535, 55.7)),
    (1.611, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.231, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-8.5733, -5.3391e-02, 8.3785e-02, -1.1239e-01, 1.3521e-01, -7.5429e-02, 1.6677e-02, 0.0),
    2: (-12.959, -7.3823e-02, -2.4247e-03, 8.9841e-02, 2.3533e-03, -3.5548e-02, 1.5358e-02, 0.0),
    4: (-5.1208, 1.3551e-01, -8.8183e-02, -5.6468e-02, 2.2453e-01, -2.674e-01, 1.1107e-01, 0.0),
    5: (-20.0, 5.4066e-04, 1.3646e-01, -6.4369e-01, -6.2114e-02, 1.0639e+00, -6.0303e-01, 0.0),
    6: (-3.7615, -2.2298e-01, 3.0813e-01, -4.5769e-01, -3.2513e-01, 1.2084e+00, -6.2875e-01, 0.0),
    7: (-2.7572, -1.2587e-01, 2.3947e-01, -5.9659e-01, 1.0884e+00, -9.2818e-01, 3.0669e-01, 0.0),
    8: (-20.0, -8.5908e-03, -1.0458e-01, 2.3576e-01, -3.1458e-01, 2.2372e-02, 3.7973e-01, -2.4653e-01),
    9: (3.8988, 3.5454e-02, -2.0406e-01, 4.5534e-01, -6.5948e-01, 4.6423e-01, -1.0314e-01, 0.0),
    10: (0.97761, 1.269e-01, -3.4082e-01, 1.0412e+00, -2.5039e+00, 3.3216e+00, -2.3089e+00, 6.4598e-01),
    11: (-0.26874, -3.3746e-01, 7.8792e-01, -1.2429e+00, 1.2128e+00, -7.2187e-01, 2.3533e-01, -3.1457e-02),
    12: (-16.618, -1.0988e-01, 5.3628e-02, -1.4011e-02, 1.2121e-03, 3.0964e-04, -8.0118e-05, 5.1703e-06),
    13: (-4.3167, -6.7837e-02, 2.5879e-02, -7.0716e-03, 1.1966e-03, -1.1998e-04, 5.2951e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9201216B2/embodiment-6")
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
