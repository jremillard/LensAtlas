"""US9606325B2/embodiment-1: miniature camera lens, 5 elements, 5.21 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.21 / 2.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.301, None),  # 1: stop
    (1.526, 0.583, (1.544, 55.9)),
    (-8.536, 0.036, None),
    (4.524, 0.263, (1.639, 23.5)),
    (1.642, 0.544, None),  # 5
    (-2.647, 0.258, (1.544, 55.9)),
    (-3.866, 1.005, None),
    (31.668, 0.678, (1.639, 23.5)),
    (-24.367, 0.303, None),
    (4.483, 0.546, (1.544, 55.9)),  # 10
    (2.133, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.25155, 1.2167e-02, 7.1948e-03, -1.7281e-02, 2.4968e-02, -1.574e-02, 0.0),
    3: (28.553, 7.9442e-02, -1.5758e-01, 2.3352e-01, -1.6347e-01, 3.3695e-02, 6.8017e-11),
    4: (-41.329, 3.7244e-02, -1.6147e-01, 3.1994e-01, -2.2014e-01, 3.2719e-02, -9.4084e-11),
    5: (-2.9514, 3.166e-03, 1.0167e-01, -1.5188e-01, 4.838e-01, -3.5223e-01, 0.0),
    6: (3.9857, 8.8119e-02, 1.3864e-02, 5.7561e-02, 2.0646e-01, -1.8958e-01, 0.0),
    7: (9.4907, 8.6447e-02, 2.6139e-02, 2.1804e-02, 1.2436e-01, -8.9434e-02, 0.0),
    8: (28.553, -9.8747e-03, -3.9146e-02, 1.3336e-02, -9.8671e-04, 1.0401e-04, 0.0),
    9: (28.553, -3.3891e-03, -4.6251e-02, 3.0765e-02, -9.5093e-03, 1.1711e-03, 0.0),
    10: (-4.7133, -1.4957e-01, 3.1019e-02, 1.5469e-02, -8.5488e-03, 1.1239e-03, 0.0),
    11: (-0.61259, -1.916e-01, 7.815e-02, -2.4204e-02, 5.3711e-03, -8.0992e-04, 5.7133e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9606325B2/embodiment-1")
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
