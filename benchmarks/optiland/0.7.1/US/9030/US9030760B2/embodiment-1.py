"""US9030760B2/embodiment-1: miniature camera lens, 4 elements, 1.52 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.52 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.184, 0.288, (1.544, 55.9)),  # 1
    (10.152, -0.002, None),
    (INF, 0.157, None),  # 3: stop
    (-11.472, 0.25, (1.64, 23.3)),
    (1.565, 0.078, None),  # 5
    (6.425, 0.557, (1.544, 55.9)),
    (-0.282, 0.025, None),
    (-100.0, 0.2, (1.544, 55.9)),
    (0.312, 0.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.64773, -3.2875e-02, -1.8558e+00, -4.2115e+00, 1.4713e+02, -9.7069e+02, 1.6649e+03, 0.0),
    2: (-90.0, -7.9906e-01, -4.4666e+00, 1.3712e+02, -2.0723e+03, 1.2653e+04, -2.7257e+04, 0.0),
    4: (-90.0, -2.102e+00, 4.5787e-01, -6.399e+01, 4.2035e+02, -8.8575e+02, 0.0, 0.0),
    5: (-1.0, -1.6815e+00, 8.7304e+00, -5.6297e+01, 1.4552e+02, -1.555e+02, 0.0, 0.0),
    6: (-89.668, -8.2759e-01, 1.8574e+01, -1.527e+02, 8.0328e+02, -2.6703e+03, 4.9597e+03, -3.94e+03),
    7: (-4.3805, -3.3115e+00, 3.3155e+01, -2.1791e+02, 8.7619e+02, -1.8855e+03, 2.0112e+03, -8.4189e+02),
    8: (-90.0, 1.3109e+00, -1.0725e+01, 3.8645e+01, -8.0428e+01, 9.9814e+01, -6.7518e+01, 1.8901e+01),
    9: (-5.9507, -2.5903e-01, -4.5847e-01, 1.5524e+00, -1.7359e+00, 2.4107e-01, 8.9923e-01, -4.5315e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9030760B2/embodiment-1")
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
