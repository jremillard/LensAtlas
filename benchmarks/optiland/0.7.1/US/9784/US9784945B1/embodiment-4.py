"""US9784945B1/embodiment-4: wide-angle lens, 4 elements, 2.49 mm, f/2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.49 / 2.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (37.037, 0.825, (1.544, 56)),  # 1
    (4.454, 1.418, None),
    (INF, 0.119, None),  # 3: stop
    (3.821, 1.435, (1.544, 56)),
    (-0.94, 0.1, None),  # 5
    (-1.415, 0.42, (1.66, 20.4)),
    (-10.855, 0.161, None),
    (1.447, 0.466, (1.544, 56)),
    (1.816, 0.513, None),
    (INF, 0.7, (1.517, 64.2)),  # 10
    (INF, 0.913, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-90.0, 7.437e-02, -1.7438e-02, 1.001e-03, 1.5968e-03, -5.4823e-04, 4.9435e-05),
    2: (-100.0, 2.4191e-01, -8.2712e-02, -4.2087e-02, 1.2039e-01, -7.4689e-02, 1.424e-02),
    4: (-21.931, -6.5459e-03, 1.443e-03, -3.3353e-01, 7.5674e-01, -1.2918e+00, 9.4339e-01),
    5: (-0.74292, 6.7713e-01, -1.5352e+00, 1.6911e+00, -9.8303e-01, 2.4648e-01, -1.1139e-02),
    6: (-0.34185, 9.7224e-01, -2.055e+00, 2.3818e+00, -1.7453e+00, 7.3731e-01, -1.2978e-01),
    7: (-100.0, 2.632e-01, -4.144e-01, 3.0497e-01, -1.316e-01, 3.2562e-02, -3.4717e-03),
    8: (-0.77398, -1.2652e-01, 3.0823e-02, -9.6254e-03, 2.7422e-03, -3.8313e-04, 1.5584e-05),
    9: (-0.72408, -5.3179e-02, -2.6914e-02, 2.0126e-02, -7.0692e-03, 1.3234e-03, -1.0096e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9784945B1/embodiment-4")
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
