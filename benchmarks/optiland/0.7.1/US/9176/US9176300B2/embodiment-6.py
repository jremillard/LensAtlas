"""US9176300B2/embodiment-6: wide-angle lens, 6 elements, 1.91 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.91 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.882, 0.507, (1.544, 55.9)),  # 1
    (1.754, 2.275, None),
    (-3.891, 1.798, (1.544, 55.9)),
    (-13.738, 1.381, None),
    (INF, -0.332, None),  # 5: stop
    (2.002, 1.38, (1.544, 55.9)),
    (-4.853, 0.746, None),
    (-5.594, 0.5, (1.639, 23.5)),
    (5.266, 0.05, None),
    (2.976, 2.206, (1.486, 85.2)),  # 10
    (-1.995, 0.1, None),
    (-5.677, 0.4, (1.639, 23.5)),
    (10.192, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.438, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (15.167, 1.6294e-03, -2.2311e-04, 1.2901e-05, -2.4649e-07, 0.0, 0.0),
    2: (-1.042, 1.0245e-02, 2.3613e-03, -2.4005e-04, -3.5303e-05, 0.0, 0.0),
    3: (1.55, -6.5943e-03, -1.0275e-04, 8.5458e-04, -5.9943e-05, 0.0, 0.0),
    4: (-7.6781, -1.0128e-02, 6.1671e-03, -9.8435e-04, 2.9262e-04, 0.0, 0.0),
    6: (-1.0273, 5.6187e-03, 7.0422e-03, -2.4744e-03, 9.7123e-04, 0.0, 0.0),
    7: (6.8274, 2.3979e-02, -1.6033e-03, 1.6804e-03, 5.0304e-04, 0.0, 0.0),
    8: (-18.956, -8.3997e-03, -5.3181e-02, 2.9816e-02, -1.237e-02, 0.0, 0.0),
    9: (9.6588, 6.1623e-03, -2.2852e-02, 9.0722e-03, -2.5546e-03, 0.0, 0.0),
    10: (-15.354, 5.605e-02, -1.2566e-02, 2.2721e-03, -1.5623e-04, 0.0, 0.0),
    11: (-0.71606, 2.652e-02, -5.0905e-03, -2.8501e-06, 4.1262e-04, 0.0, 0.0),
    12: (7.9329, -4.9816e-02, 9.8813e-03, -5.3725e-03, 7.3457e-04, 2.6745e-04, -1.7561e-05),
    13: (8.4762, -6.046e-02, 1.1864e-02, -1.2136e-03, -9.8816e-05, 1.1174e-04, -7.4617e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176300B2/embodiment-6")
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
