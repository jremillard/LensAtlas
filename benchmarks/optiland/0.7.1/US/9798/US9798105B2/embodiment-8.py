"""US9798105B2/embodiment-8: wide-angle lens, 4 elements, 1.48 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.48 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.582, 1.49, (1.544, 56)),  # 1
    (3.16, 1.527, None),
    (5.714, 1.65, (1.66, 20.4)),
    (4.528, 0.194, None),
    (INF, 0.051, None),  # 5: stop
    (1.55, 1.43, (1.544, 56)),
    (-0.958, 0.136, None),
    (-8.122, 0.66, (1.634, 23.8)),
    (1.619, 0.2, None),
    (INF, 0.42, (1.517, 64.2)),  # 10
    (INF, 0.2, None),
    (INF, 0.6, (1.517, 64.2)),
    (INF, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.615, 7.1822e-03, -4.019e-04, 1.1968e-05, -1.701e-07),
    2: (-17.761, 1.1749e-01, -3.3939e-02, 1.3192e-02, 0.0),
    3: (6.0782, -4.2216e-02, 8.4955e-03, -3.6409e-03, 3.8131e-04),
    4: (33.633, -1.8851e-01, 7.235e-02, 9.32e-02, -3.8437e-01),
    6: (-4.756, -4.5065e-02, 3.0156e-02, -1.3613e-01, 0.0),
    7: (-1.4703, 6.0007e-02, -1.377e-01, 4.5753e-02, -2.4734e-02),
    8: (50.0, -1.6626e-01, 1.944e-01, -3.4025e-01, 1.844e-01),
    9: (-11.659, -7.1539e-02, 4.9359e-02, -3.5029e-02, 1.1451e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-8")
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
