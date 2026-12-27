"""US9726857B2/embodiment-1: miniature camera lens, 6 elements, 6.61 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.61 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.34, None),  # 1: stop
    (3.33, 0.478, (1.514, 56.8)),
    (98.781, 0.125, None),
    (1.566, 0.24, (1.639, 23.5)),
    (1.055, 0.136, None),  # 5
    (3.106, 0.931, (1.544, 55.9)),
    (-40.867, 0.151, None),
    (3.678, 0.502, (1.639, 23.5)),
    (4.569, 0.502, None),
    (-3.999, 0.482, (1.639, 23.5)),  # 10
    (-4.029, 0.528, None),
    (-14.182, 0.68, (1.535, 55.7)),
    (4.502, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.376, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (3.4923, 3.0834e-02, -8.02e-02, 8.8754e-02, -6.1718e-02, 2.1671e-02, -2.9876e-03),
    3: (-90.0, 2.614e-02, -2.5567e-02, 2.5292e-02, -1.5997e-02, 5.0245e-03, -2.7579e-04),
    4: (-6.3774, -1.6394e-01, 1.0936e-01, -3.5261e-02, 3.9652e-03, 1.7848e-03, -6.1482e-04),
    5: (-3.5499, -1.3995e-01, 1.1578e-01, -4.3736e-02, 1.1105e-02, -2.7668e-03, 2.6249e-04),
    6: (0.81821, 3.3134e-02, -1.8676e-02, 2.9275e-02, -2.2565e-02, 7.6815e-03, -1.0763e-03),
    7: (90.0, 4.9508e-02, 5.5933e-03, -2.7465e-02, 1.5461e-02, -4.988e-03, 6.7912e-04),
    8: (-2.5971, -1.4601e-02, 4.6484e-02, -5.9632e-02, 4.4888e-02, -1.7382e-02, 2.4484e-03),
    9: (-14.832, -4.3637e-02, 7.9441e-02, -8.9278e-02, 6.3478e-02, -2.3873e-02, 3.1987e-03),
    10: (0.42223, -4.6915e-03, 1.1363e-01, -1.5486e-01, 9.4633e-02, -3.8329e-02, 7.34e-03),
    11: (-5.9107, -2.1833e-03, 9.7161e-02, -8.655e-02, 3.0844e-02, -8.0901e-03, 1.9784e-03),
    12: (14.384, -1.6731e-01, 1.364e-01, -1.4661e-01, 1.0615e-01, -4.8064e-02, 8.9165e-03),
    13: (-66.561, -5.3762e-02, 5.3248e-03, 2.8656e-03, -2.4947e-03, 6.5169e-04, -5.939e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726857B2/embodiment-1")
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
