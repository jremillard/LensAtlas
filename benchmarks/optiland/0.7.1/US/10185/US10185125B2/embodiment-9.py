"""US10185125B2/embodiment-9: miniature camera lens, 5 elements, 2.88 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.807, 0.261, (1.544, 55.9)),  # 1
    (3.301, 0.118, None),
    (INF, 0.059, None),  # 3: stop
    (3.956, 0.442, (1.544, 55.9)),
    (-2.791, 0.175, None),  # 5
    (-3.641, 0.23, (1.66, 20.4)),
    (6.616, -0.049, None),
    (INF, 0.318, None),
    (64.311, 1.044, (1.582, 30.2)),
    (-0.618, 0.066, None),  # 10
    (-16.088, 0.3, (1.584, 28.2)),
    (0.557, 0.6, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.281, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.87507, -1.267e-01, -3.8589e-01, 1.2669e+00, -3.9972e+00, 5.6506e+00, -2.7028e+00, 0.0),
    2: (-2.8496, -1.8431e-01, -2.6693e-01, 6.8168e-01, -1.2712e+00, 1.8121e+00, 0.0, 0.0),
    4: (-0.0000048135, -1.4351e-01, 2.1113e-01, -2.081e+00, 8.8321e+00, -1.5399e+01, 9.7139e+00, 0.0),
    5: (1.3038, -4.2124e-01, 6.0858e-01, -1.2497e+00, 2.0265e+00, -2.1556e+00, 0.0, 0.0),
    6: (12.09, -1.0106e+00, 2.3055e+00, -4.8352e+00, 1.0734e+01, -1.7826e+01, 1.0565e+01, 0.0),
    7: (-36.637, -7.5379e-01, 1.6908e+00, -2.5761e+00, 2.9417e+00, -2.7161e+00, 1.1792e+00, 0.0),
    9: (-59.003, -1.0061e-01, -2.3579e-01, 9.768e-01, -2.4889e+00, 3.6754e+00, -2.9079e+00, 9.2452e-01),
    10: (-5.5101, -3.9752e-01, 9.66e-01, -2.1655e+00, 2.8381e+00, -2.1138e+00, 8.2347e-01, -1.2746e-01),
    11: (-90.0, -4.061e-01, 4.5167e-01, -1.1922e+00, 1.8039e+00, -1.4212e+00, 5.6283e-01, -8.8978e-02),
    12: (-5.8795, -1.9759e-01, 1.2443e-01, -5.8662e-02, 1.8851e-02, -4.1267e-03, 5.4799e-04, -3.3034e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-9")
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
