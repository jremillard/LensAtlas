"""US9904034B2/embodiment-1: miniature camera lens, 4 elements, 2.59 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.59 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.111, None),  # 1: stop
    (1.227, 0.405, (1.544, 56)),
    (8.624, 0.384, None),
    (-1.904, 0.363, (1.66, 20.4)),
    (-9.68, 0.449, None),  # 5
    (-6.61, 0.507, (1.544, 56)),
    (-0.728, 0.104, None),
    (2.037, 0.37, (1.544, 56)),
    (0.605, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.56977, 4.0621e-02, 2.7381e-02, -6.1802e-02, -5.9164e-01, 0.0, 0.0, 0.0),
    3: (-90.0, -5.9461e-02, -2.4539e-01, -4.3001e-02, -1.0261e+00, 0.0, 0.0, 0.0),
    4: (5.1726, -2.3752e-01, -2.8608e-01, 4.2319e-01, -4.3566e+00, 8.9928e+00, 0.0, 0.0),
    5: (-4.8144, -1.4837e-01, 5.1023e-02, -6.0251e-01, 1.1833e+00, -1.0829e+00, 8.5499e-01, 0.0),
    6: (37.536, 1.368e-01, -3.2035e-01, 3.8645e-01, -1.6415e-01, -1.7047e-01, 1.1964e-01, 0.0),
    7: (-4.0602, -2.41e-01, 3.9719e-01, -7.8259e-01, 1.4077e+00, -1.2771e+00, 5.2563e-01, -7.8926e-02),
    8: (-9.5031, -2.6306e-01, -2.0486e-02, 3.9583e-01, -3.8489e-01, 1.7578e-01, -4.0892e-02, 3.8279e-03),
    9: (-3.7613, -2.4718e-01, 1.8698e-01, -1.1059e-01, 4.3786e-02, -6.7643e-03, -1.023e-03, 2.9616e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904034B2/embodiment-1")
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
