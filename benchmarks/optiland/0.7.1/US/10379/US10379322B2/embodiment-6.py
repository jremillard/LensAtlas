"""US10379322B2/embodiment-6: miniature camera lens, 5 elements, 9.61 mm, f/2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9.61 / 2.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.671, 19.3)),  # 1
    (INF, 0.2, None),
    (2.835, 0.953, (1.545, 56.1)),
    (18.225, 0.083, None),
    (INF, 0.239, None),  # 5: stop
    (-6.037, 0.355, (1.65, 21.5)),
    (3.109, 0.505, None),
    (3.214, 0.984, (1.671, 19.3)),
    (-7.291, 0.04, None),
    (-21.158, 0.505, (1.582, 30.2)),  # 10
    (-2.785, 0.04, None),
    (12.111, 0.511, (1.671, 19.3)),
    (1.841, 2.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.033, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.37298, 2.1683e-03, 3.0248e-03, -3.1849e-03, 1.1332e-03, -1.8332e-04, 0.0, 0.0),
    4: (-99.0, 8.1205e-03, -1.6465e-03, 1.6937e-03, -1.5408e-03, 2.4116e-04, 0.0, 0.0),
    6: (-82.815, -1.1828e-01, 1.4031e-01, -8.1881e-02, 2.6581e-02, -4.6943e-03, 3.5782e-04, 0.0),
    7: (-6.3967, -1.2215e-01, 1.297e-01, -5.4056e-02, 5.8609e-03, 3.0161e-03, -1.0634e-03, 1.0136e-04),
    8: (-1.7789, -4.5513e-02, -2.1774e-03, 2.4695e-02, -1.5586e-02, 4.2872e-03, -5.3202e-04, 2.3687e-05),
    9: (-95.942, 3.0294e-02, -1.1847e-01, 1.2561e-01, -6.8565e-02, 2.0594e-02, -3.2854e-03, 2.2303e-04),
    10: (90.0, 7.1857e-02, -1.5348e-01, 1.4042e-01, -6.7516e-02, 1.7193e-02, -2.3354e-03, 1.4514e-04),
    11: (-26.248, 5.7047e-03, -7.7173e-02, 1.0286e-01, -6.3174e-02, 1.9844e-02, -3.2041e-03, 2.1516e-04),
    12: (29.596, 4.6925e-02, -1.7453e-01, 2.2448e-01, -1.5581e-01, 5.9219e-02, -1.1678e-02, 9.3862e-04),
    13: (-10.29, 8.4795e-02, -1.4112e-01, 1.5105e-01, -1.0393e-01, 4.2398e-02, -9.2654e-03, 8.3402e-04),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10379322B2/embodiment-6")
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
