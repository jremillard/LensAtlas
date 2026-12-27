"""US10859799B2/embodiment-6: miniature camera lens, 3 elements, 6.408 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.408 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.828, None),  # 1: stop
    (2.543498707, 1.307, (1.544, 55.96)),
    (5.839979159, 1.275, None),
    (-5.212892642, 0.328, (1.643, 22.47)),
    (17.51212856, 0.458, None),  # 5
    (1.492846474, 0.75, (1.584, 29.89)),
    (2.353112269, 1.983, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.1245295, -6.015389e-03, 7.426505e-03, -7.768166e-03, 4.251496e-03, -1.34825e-03, 2.25955e-04, -1.614157e-05),
    3: (0.000000002620513, 1.061205e-03, 1.553492e-03, -2.373867e-03, 1.310521e-03, -4.489397e-04, 6.587337e-05, -3.486592e-06),
    4: (0.0, -8.093541e-02, 1.040768e-01, -7.136908e-02, 3.432147e-02, -1.041187e-02, 1.761587e-03, -1.293205e-04),
    5: (0.0, -2.051245e-01, 2.213637e-01, -1.6166e-01, 8.563444e-02, -2.886311e-02, 5.520032e-03, -4.507251e-04),
    6: (-1.436301, -1.117759e-01, 6.382562e-02, -3.492408e-02, 1.323012e-02, -3.088356e-03, 3.970516e-04, -2.136946e-05),
    7: (-4.701137, 1.096538e-02, -2.190254e-02, 8.149526e-03, -1.496251e-03, 8.158644e-05, 1.174799e-05, -1.366671e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10859799B2/embodiment-6")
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
