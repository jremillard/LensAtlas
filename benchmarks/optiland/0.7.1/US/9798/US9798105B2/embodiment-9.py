"""US9798105B2/embodiment-9: wide-angle lens, 4 elements, 1.43 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.43 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.662, 1.49, (1.544, 56)),  # 1
    (3.101, 1.678, None),
    (7.715, 1.65, (1.66, 20.4)),
    (4.545, 0.194, None),
    (INF, 0.051, None),  # 5: stop
    (1.369, 1.22, (1.544, 56)),
    (-1.054, 0.129, None),
    (8.333, 0.354, (1.634, 23.8)),
    (1.241, 0.2, None),
    (INF, 0.42, (1.517, 64.2)),  # 10
    (INF, 0.2, None),
    (INF, 0.6, (1.517, 64.2)),
    (INF, 0.822, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-17.615, 7.1822e-03, -4.019e-04, 1.1968e-05, -1.701e-07),
    2: (-17.761, 1.1697e-01, -3.37e-02, 1.3192e-02, 0.0),
    3: (-0.23509, -4.6613e-02, 1.8186e-02, -1.5037e-02, 3.888e-03),
    4: (34.38, -1.8422e-01, 9.1967e-02, 3.967e-02, -3.4326e-01),
    6: (-2.0382, -8.8644e-02, 1.1529e-01, -1.7692e-01, 0.0),
    7: (-1.4371, 1.008e-01, -2.455e-01, 1.541e-01, -8.2296e-02),
    8: (-48.452, -3.7871e-01, 3.6087e-01, -6.6833e-01, 3.9683e-01),
    9: (-8.953, -1.0106e-01, 2.6459e-02, -1.4171e-02, 1.5614e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-9")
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
