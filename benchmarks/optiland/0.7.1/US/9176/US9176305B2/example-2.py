"""US9176305B2/example-2: camera lens, 6 elements, 4.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.5249, 1.75, (1.58913, 61.1)),  # 1
    (3.0756, 1.5, None),
    (9.2843, 2.5, (1.883, 40.8)),
    (-19.9557, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-10.1103, 0.8, (1.61396, 25.5)),
    (5.8412, 0.5, None),
    (19.9542, 2.95, (1.58313, 59.4)),
    (-4.1655, 0.15, None),
    (4.6898, 2.85, (1.53389, 56)),  # 10
    (-6.3523, 1.0, None),
    (-5.1641, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.1533, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 3.3471362e-02, -8.3673761e-02, 9.5484335e-02, -5.9464259e-02, 1.9447384e-02, -2.7262568e-03),
    7: (-1.0, 7.5887798e-03, -1.3390684e-02, 6.443836e-03, 2.1440105e-03, -2.0973921e-03, 3.6461745e-04),
    10: (-1.0, -1.6311585e-03, 2.6360238e-03, -1.4208349e-03, 6.8225109e-04, -1.6402261e-04, 2.1135077e-05),
    11: (-1.0, 1.0977267e-02, -1.0074125e-02, 4.9602527e-03, -1.6472167e-03, 3.5843224e-04, -3.0117905e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
