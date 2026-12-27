"""US9823445B2/embodiment-4: wide-angle lens, 7 elements, 1.44 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.44 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-153.397, 1.794, (1.544, 55.9)),  # 1
    (4.902, 1.795, None),
    (-12.473, 0.604, (1.583, 30.2)),
    (1.578, 0.976, None),
    (-2.646, 0.608, (1.544, 55.9)),  # 5
    (-30.705, 0.051, None),
    (2.542, 0.9, (1.583, 30.2)),
    (-3.481, 0.667, None),
    (INF, 0.082, None),  # 9: stop
    (2.437, 1.102, (1.639, 23.5)),  # 10
    (0.598, 0.01, (1.514, 38.8)),
    (0.556, 2.496, (1.544, 55.9)),
    (-2.485, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.896, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (21.3, -5.3702e-05, -4.8497e-07, -3.7403e-09, 0.0, 0.0),
    2: (-0.06408, 6.1866e-03, -1.3596e-03, 4.2334e-05, 0.0, 0.0),
    3: (-7.0777, 1.6477e-02, -4.2308e-03, 6.4613e-04, -4.1568e-05, 0.0),
    4: (0.21377, -1.5532e-01, 1.4279e-01, -1.1174e-01, 3.1052e-02, 0.0),
    5: (-6.9223, -1.9696e-01, 4.5184e-02, 5.1805e-02, -3.208e-02, 0.0),
    6: (77.932, -8.2747e-02, 5.2256e-02, -2.0191e-02, 2.5532e-03, 0.0),
    7: (0.05617, 3.0584e-03, -1.146e-02, -1.0293e-03, -1.6368e-03, 0.0),
    8: (-21.137, -4.9206e-02, 4.6971e-02, -3.2837e-02, 5.7262e-03, 0.0),
    10: (-0.75257, -4.4744e-02, 7.5785e-02, -3.7565e-01, 8.4748e-01, -6.5916e-01),
    11: (-0.84736, -3.0613e-01, 2.9385e-01, -1.322e-01, -6.7252e-02, 2.2056e-02),
    12: (-1.3887, -6.8637e-01, 3.1065e+00, -4.8724e+00, 3.3798e+00, -8.8509e-01),
    13: (-12.986, -3.0906e-02, 2.7998e-04, 1.6576e-02, -8.8032e-03, 9.5231e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9823445B2/embodiment-4")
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
