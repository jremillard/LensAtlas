"""US11668907B2/embodiment-8: miniature camera lens, 6 elements, 7.25 mm, f/2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.25 / 2.48

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.755, None),  # 1: stop
    (1.654, 1.158, (1.545, 56.1)),
    (20.438, 0.061, None),
    (3.764, 0.235, (1.669, 19.4)),
    (2.128, 0.751, None),  # 5
    (100.0, 0.235, (1.534, 55.9)),
    (20.933, 0.084, None),
    (INF, 0.296, None),
    (-5.556, 0.24, (1.544, 56)),
    (5.752, 1.119, None),  # 10
    (-3.915, 0.538, (1.669, 19.4)),
    (-2.261, 0.031, None),
    (-2.075, 0.422, (1.544, 56)),
    (-3.973, 0.3, None),
    (INF, 0.11, (1.517, 64.2)),  # 15
    (INF, 0.406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3533, 4.9031e-03, -4.9347e-04, -6.1417e-03, 1.4911e-02, -1.2263e-02, 4.6989e-03, -7.5e-04, 0.0, 0.0),
    3: (0.0, -3.141e-01, 7.6712e-01, -9.3968e-01, 6.5811e-01, -2.698e-01, 6.0508e-02, -5.7748e-03, 0.0, 0.0),
    4: (0.0, -3.9505e-01, 9.5548e-01, -1.0428e+00, 4.8839e-01, -1.4329e-02, -6.0721e-02, 1.4306e-02, 0.0, 0.0),
    5: (0.0, -1.3985e-01, 5.4446e-01, -1.001e+00, 1.5613e+00, -1.9671e+00, 1.4439e+00, -4.1247e-01, 0.0, 0.0),
    6: (0.0, 7.0678e-02, -1.4054e-01, -1.2994e-02, -7.4159e-02, -2.6269e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 1.7744e-02, -2.9033e-01, 7.6061e-02, -3.4102e-01, 3.1397e-01, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -2.2867e-01, 1.2079e-01, -2.3026e+00, 8.5173e+00, -1.9502e+01, 2.4484e+01, -1.2168e+01, 0.0, 0.0),
    10: (0.0, -5.4523e-02, -3.5693e-02, -1.0377e-01, 5.7111e-01, -9.1688e-01, 9.0575e-01, -3.9927e-01, 0.0, 0.0),
    11: (0.0, -2.4555e-03, 4.4871e-02, -5.1482e-02, 2.4717e-02, -4.9364e-03, 4.3785e-04, -3.6912e-05, 0.0, 0.0),
    12: (0.0, -3.0218e-03, 2.9363e-02, -1.9123e-02, 1.7136e-02, -1.8808e-02, 1.1161e-02, -2.9635e-03, 2.8632e-04, 0.0),
    13: (0.0, 8.759e-02, -1.9039e-01, 2.9714e-01, -2.3061e-01, 9.8259e-02, -2.1602e-02, 1.5698e-03, 2.0734e-04, -3.2414e-05),
    14: (0.0, 3.7856e-02, -1.3197e-01, 1.4794e-01, -8.3556e-02, 2.4955e-02, -3.1027e-03, -2.7487e-04, 1.2887e-04, -1.1135e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11668907B2/embodiment-8")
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
