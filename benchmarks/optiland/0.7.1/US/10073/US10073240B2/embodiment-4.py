"""US10073240B2/embodiment-4: miniature camera lens, 3 elements, 0.748 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 0.748 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.869173, 3.76, (1.565, 58)),  # 1
    (2.301914347, 9.325, None),
    (-5.095994046, 2.45, (1.661, 20.4)),
    (-3.325599349, 2.414, None),
    (INF, -0.088, None),  # 5: stop
    (2.083029734, 2.422, (1.565, 58)),
    (-4.38946914, 0.5, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.789371, 1.122448e-05, -3.805297e-08, -1.382262e-09, -5.37559e-12),
    2: (-1.17553, 6.031157e-03, -7.461882e-05, 7.024257e-06, 6.108866e-07),
    3: (-0.01328151, 1.078556e-03, 5.548639e-04, -2.442256e-05, 5.350328e-07),
    4: (-2.022809, 2.279475e-03, -1.407536e-04, 3.040304e-05, -1.222577e-06),
    6: (-3.528113, 5.611045e-02, 2.053601e-02, -1.000708e-01, 1.12025e-01),
    7: (3.701266, 9.235173e-02, 5.353699e-02, -1.242256e-02, 9.206557e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10073240B2/embodiment-4")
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
