"""US12044847B2/table-14: miniature camera lens, 5 elements, 2.788 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.788 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.84219, 6.117399, (1.497, 81.61)),  # 1
    (12.62555, 5.924382, None),
    (-37.0327, 3.429817, (1.565, 54.5)),
    (5.88556, 5.305191, None),
    (17.99395, 14.79391, (1.565, 58)),  # 5
    (-5.76903, -0.4855, None),
    (INF, 0.535498, None),  # 7: stop
    (8.19404, 4.011739, (1.565, 58)),
    (-3.84363, 0.050366, None),
    (-4.34991, 2.088275, (1.661, 20.4)),  # 10
    (16.6609, 0.6, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 3.254927, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.131249, 3.99823e-05, 9.03636e-08, 1.91025e-09, -1.18567e-11),
    4: (-0.069541, -8.55712e-04, -1.96175e-06, -1.39344e-08, -4.1709e-09),
    5: (-0.324555, -9.07093e-04, -1.02465e-05, -8.18157e-08, -2.42621e-09),
    6: (0.009216, 8.80963e-04, 3.14497e-05, -3.15863e-06, 1.44613e-07),
    8: (-0.292346, -1.02138e-03, -1.18559e-04, 1.34404e-05, -2.80681e-06),
    9: (-0.18604, 4.33629e-03, -2.91588e-04, 9.11419e-06, 1.28365e-07),
    10: (-6.17195, 1.58379e-03, -1.81549e-04, -1.18213e-05, 1.92716e-06),
    11: (27.541383, 7.56932e-03, -7.83858e-04, 4.7912e-05, -1.73591e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12044847B2/table-14")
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
