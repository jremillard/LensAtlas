"""US9030760B2/embodiment-3: miniature camera lens, 4 elements, 1.65 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.65 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.995, 0.309, (1.542, 62.9)),  # 1
    (4.928, 0.007, None),
    (INF, 0.17, None),  # 3: stop
    (32.0, 0.219, (1.65, 21.4)),
    (1.932, 0.123, None),  # 5
    (73.463, 0.484, (1.535, 55.7)),
    (-0.298, 0.031, None),
    (-2.345, 0.2, (1.535, 55.7)),
    (0.371, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.264, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.3732, -6.2222e-02, -1.4826e-01, -2.2748e+01, 2.1886e+02, -9.4419e+02, 1.3137e+03, 0.0),
    2: (44.239, -6.8262e-01, -5.8744e+00, 1.5494e+02, -2.1403e+03, 1.2652e+04, -2.7264e+04, 0.0),
    4: (-90.0, -2.016e+00, 5.8083e+00, -1.0796e+02, 5.8387e+02, -1.0145e+03, 0.0, 0.0),
    5: (3.0991, -1.5502e+00, 7.022e+00, -5.1092e+01, 1.502e+02, -1.6013e+02, 0.0, 0.0),
    6: (90.0, -1.035e+00, 1.9075e+01, -1.5154e+02, 8.012e+02, -2.6702e+03, 4.9602e+03, -3.9405e+03),
    7: (-4.5638, -3.1737e+00, 3.3212e+01, -2.1775e+02, 8.7601e+02, -1.8863e+03, 2.007e+03, -8.3375e+02),
    8: (-90.0, 1.1137e+00, -1.0882e+01, 3.9393e+01, -8.0183e+01, 9.9149e+01, -6.7868e+01, 1.8964e+01),
    9: (-7.0432, -3.1834e-01, -3.6954e-01, 1.4151e+00, -1.5206e+00, -2.8499e-03, 9.5608e-01, -4.3035e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030760B2/embodiment-3")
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
