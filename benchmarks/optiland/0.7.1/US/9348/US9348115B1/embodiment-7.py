"""US9348115B1/embodiment-7: wide-angle lens, 5 elements, 1.52 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.52 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.681, 0.8, (1.544, 55.9)),  # 1
    (2.253, 2.229, None),
    (-3.94, 2.548, (1.639, 23.5)),
    (-2.739, 1.419, None),
    (INF, -0.04, None),  # 5: stop
    (2.821, 1.001, (1.544, 55.9)),
    (-1.698, 0.16, None),
    (-0.792, 0.3, (1.639, 23.5)),
    (-2.215, 0.055, None),
    (2.123, 1.085, (1.544, 55.9)),  # 10
    (-77.793, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.4, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.711, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (91.926, 3.1941e-03, -3.306e-04, 1.3651e-05, -2.1569e-07),
    2: (-0.11077, 4.4778e-03, -2.4932e-04, 2.423e-04, -4.8345e-05),
    3: (-0.10503, 1.7355e-03, 7.9458e-04, -1.9626e-04, 7.978e-06),
    4: (-5.3489, -7.3757e-03, 2.3728e-03, -5.2718e-04, 4.8371e-05),
    6: (-67.4, 3.4395e-01, -8.4455e-01, 1.308e+00, -1.1486e+00),
    7: (-2.2204, -2.378e-01, -9.9843e-02, 3.201e-01, -2.587e-01),
    8: (-4.7407, -4.5491e-01, 8.0954e-01, -6.9326e-01, 2.549e-01),
    9: (-42.238, -5.9655e-02, 4.1883e-01, -3.1505e-01, 1.0565e-01),
    10: (-5.0168, -1.4726e-01, 1.5434e-01, -9.9062e-02, 2.5273e-02),
    11: (99.0, 6.3499e-03, -3.0683e-02, 8.0049e-03, -2.0742e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9348115B1/embodiment-7")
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
