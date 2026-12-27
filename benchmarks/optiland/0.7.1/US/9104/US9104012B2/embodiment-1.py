"""US9104012B2/embodiment-1: miniature camera lens, 4 elements, 2.86 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.101, None),  # 1: stop
    (1.332, 0.52, (1.544, 55.9)),
    (221.659, 0.118, None),
    (-6.924, 0.367, (1.64, 23.3)),
    (6.837, 0.373, None),  # 5
    (-1.685, 0.327, (1.544, 55.9)),
    (-0.824, 0.464, None),
    (4.003, 0.301, (1.544, 55.9)),
    (0.953, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.237, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.8689, 4.391e-02, -3.804e-01, 1.3458e+00, -2.5468e+00, 0.0, 0.0, 0.0),
    3: (-89.999, -2.532e-01, -5.9623e-01, 6.731e-01, -5.8332e-01, 0.0, 0.0, 0.0),
    4: (-68.458, -3.3479e-01, -3.7789e-01, 1.2012e-01, 2.0032e+00, -1.1766e+00, 0.0, 0.0),
    5: (55.303, -2.6259e-02, -2.1465e-01, 3.1374e-01, -1.1221e-01, 7.955e-02, 0.0, 0.0),
    6: (2.8299, 1.593e-01, -2.1527e-01, -2.6635e-01, 4.0907e-01, 1.3282e+00, -2.6197e+00, 1.2826e+00),
    7: (-2.6666, -8.0285e-02, -8.9295e-01, 4.6881e+00, -1.2938e+01, 1.9129e+01, -1.3273e+01, 3.4166e+00),
    8: (2.5, -3.8713e-01, 2.0065e-01, -1.5948e-03, -3.8876e-02, 1.6849e-02, -3.0733e-03, 2.1475e-04),
    9: (-5.0759, -2.3652e-01, 1.6247e-01, -8.2849e-02, 2.75e-02, -5.431e-03, 5.1898e-04, -1.1954e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9104012B2/embodiment-1")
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
