"""US11307385B2/embodiment-7: wide-angle lens, 4 elements, 0.82 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.82 / 2.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.163, 0.358, (1.545, 56.1)),  # 1
    (47.953, 0.835, None),
    (INF, 0.03, None),  # 3: stop
    (2.015, 0.493, (1.534, 55.9)),
    (0.807, 0.036, None),  # 5
    (0.439, 0.577, (1.544, 56)),
    (-0.43, -0.236, None),
    (INF, 0.266, None),
    (-1.396, 0.28, (1.66, 20.4)),
    (0.829, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-21.028, 7.2501e-01, -1.0015e+00, 1.1141e+00, -8.301e-01, 4.3301e-01, -1.5204e-01, 2.4101e-02),
    2: (0.0, 2.5719e+00, -1.0857e+01, 8.5118e+01, -4.3663e+02, 1.2835e+03, -1.8908e+03, 1.0662e+03),
    4: (-86.71, 1.1992e+00, -4.1529e+01, 5.5321e+02, -4.2411e+03, 1.1595e+04, 0.0, 0.0),
    5: (-15.074, -6.8321e+00, 4.5307e+01, -3.9193e+02, 2.0576e+03, -5.5956e+03, 6.0583e+03, 0.0),
    6: (-5.737, -1.1039e+00, 7.821e+00, -1.0879e+02, 3.9022e+02, -4.0842e+02, 0.0, 0.0),
    7: (-7.7728, 4.641e-01, -6.2778e+00, -6.0559e+01, 5.292e+02, -1.4298e+03, 1.3553e+03, 0.0),
    9: (0.045562, 3.4431e+00, -6.0195e+01, 2.8808e+02, -4.3863e+02, -5.001e+02, 2.0406e+03, -1.4991e+03),
    10: (-15.403, -6.8369e-01, -4.3037e+00, 3.8697e+01, -1.1436e+02, 1.6624e+02, -1.2082e+02, 3.5051e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11307385B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
