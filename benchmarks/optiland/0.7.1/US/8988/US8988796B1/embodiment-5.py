"""US8988796B1/embodiment-5: miniature camera lens, 4 elements, 2.24 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.24 / 2.51

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.367, 0.3, (2.144, 17.8)),  # 1
    (1.11, 0.144, None),
    (INF, -0.015, None),  # 3: stop
    (3.909, 1.483, (1.525, 70.3)),
    (-0.932, 0.325, None),  # 5
    (-0.341, 0.277, (1.639, 23.5)),
    (-0.651, 0.03, None),
    (0.897, 0.606, (1.565, 57)),
    (3.302, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.342, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.1992, 5.8324e-02, -1.4402e-01, 1.0028e+00, -4.0021e+00, 8.9035e+00, -9.8479e+00, 3.0263e+00),
    2: (1.9195, 1.2422e-01, -5.2189e-01, 4.2713e+00, 1.8016e+01, -4.2193e+02, 2.2697e+03, -4.1004e+03),
    4: (21.734, -9.9032e-02, 5.9983e+00, -1.1966e+02, 1.4083e+03, -9.4428e+03, 3.3923e+04, -5.061e+04),
    5: (-0.72786, -1.2252e-01, 5.299e-01, -3.0301e+00, 7.9248e+00, -1.0795e+01, 6.3429e+00, -8.0066e-01),
    6: (-0.98774, 2.5606e+00, -7.974e+00, 1.4853e+01, -1.148e+01, -4.474e+00, 1.2594e+01, -5.416e+00),
    7: (-3.1767, -1.2881e-01, -6.617e-01, 1.1888e+00, -4.2607e-01, -5.172e-01, 5.0722e-01, -1.2485e-01),
    8: (-0.83817, -4.2259e-01, 4.3675e-01, -4.6275e-01, 3.138e-01, -1.2912e-01, 2.9275e-02, -2.8533e-03),
    9: (-24.331, 3.5717e-01, -4.5759e-01, 2.9937e-01, -1.1921e-01, 2.8364e-02, -3.7104e-03, 2.0238e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8988796B1/embodiment-5")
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
