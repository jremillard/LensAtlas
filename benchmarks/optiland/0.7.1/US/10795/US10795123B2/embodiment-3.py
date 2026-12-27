"""US10795123B2/embodiment-3: wide-angle lens, 6 elements, 1.11 mm, f/1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.11 / 1.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.677, 1.25, (1.806, 40.7)),  # 1
    (4.785, 2.6, None),
    (-9.734, 1.799, (1.544, 56)),
    (3.672, 2.95, None),
    (-33.22, 3.484, (1.669, 19.5)),  # 5
    (-5.054, 2.204, None),
    (INF, 0.081, None),  # 7: stop
    (3.647, 3.085, (1.544, 56)),
    (-1.146, 0.03, (1.485, 53.2)),
    (-1.166, 0.639, (1.669, 19.5)),  # 10
    (-2.665, 1.025, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 1.154, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-99.0, 1.1118e-02, -8.1204e-04, 4.0026e-05, -1.3199e-06, 1.7939e-08),
    4: (-1.0166, 2.4142e-02, -2.2362e-04, -4.4367e-04, 3.7059e-05, -8.2585e-07),
    5: (99.0, -1.217e-03, -1.6025e-05, -1.7877e-07, 1.6693e-06, 0.0),
    6: (-1.9916, 4.3732e-04, 2.8503e-05, 2.9292e-06, 1.0212e-06, 0.0),
    8: (-2.5858, 1.4357e-02, -3.2525e-03, 3.1849e-03, -9.89e-04, 0.0),
    9: (-0.43412, -2.5104e-01, 3.3742e-01, -7.909e-02, -5.8084e-02, 2.5476e-02),
    10: (-0.47674, -1.4888e-01, 1.425e-01, -1.5477e-02, -2.4926e-02, 9.3746e-03),
    11: (-1.1811, -3.8271e-03, 9.3515e-03, -1.5086e-03, 1.7255e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10795123B2/embodiment-3")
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
