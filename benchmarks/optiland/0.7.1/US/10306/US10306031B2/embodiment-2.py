"""US10306031B2/embodiment-2: miniature camera lens, 4 elements, 8.41 mm, f/2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 8.41 / 2.74

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.441, None),  # 1: stop
    (2.424, 1.265, (1.545, 56)),
    (24.69, 0.365, None),
    (200.0, 0.35, (1.671, 19.3)),
    (2.061, 0.221, None),  # 5
    (2.02, 0.983, (1.65, 21.5)),
    (8.106, 0.6, None),
    (-2.407, 0.931, (1.614, 26)),
    (-3.522, 3.4, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 0.326, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.37659, -9.3697e-04, 8.4716e-04, -3.6074e-03, 1.1683e-03, -3.1832e-04, 0.0, 0.0),
    3: (45.53, 3.927e-02, -3.3258e-02, -9.9979e-04, 3.0156e-03, -4.9592e-04, 0.0, 0.0),
    4: (-90.0, 7.9648e-02, -6.511e-02, 3.7244e-02, -1.1822e-02, 1.7791e-03, 0.0, 0.0),
    5: (-5.6892, 7.4676e-03, -3.7618e-03, 3.6513e-03, 1.687e-02, -5.6791e-03, 0.0, 0.0),
    6: (-0.45302, -9.7991e-02, 4.13e-02, -2.8623e-02, 1.3362e-02, 4.644e-03, -3.7447e-03, 0.0),
    7: (20.334, 1.9059e-02, 1.3411e-02, -2.8368e-02, 3.5898e-02, -1.4971e-02, 1.996e-03, 0.0),
    8: (0.36062, 1.6653e-02, -7.0089e-03, 3.1175e-02, -4.9174e-02, 4.3041e-02, -1.8099e-02, 3.2108e-03),
    9: (1.1439, 3.8496e-03, -3.3796e-03, -3.1104e-03, 6.9763e-03, -5.4655e-03, 1.8702e-03, -2.4113e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10306031B2/embodiment-2")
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
