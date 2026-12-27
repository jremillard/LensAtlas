"""US10185125B2/embodiment-7: miniature camera lens, 5 elements, 3.42 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.42 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.52, 0.475, (1.545, 56.1)),  # 1
    (4.501, 0.071, None),
    (INF, 0.333, None),  # 3: stop
    (-9.579, 0.389, (1.545, 56.1)),
    (-1.684, -0.23, None),  # 5
    (INF, 0.26, None),
    (-5.43, 0.23, (1.66, 20.4)),
    (3.867, 0.404, None),
    (-4.576, 0.895, (1.639, 23.3)),
    (-1.015, 0.219, None),  # 10
    (-98.91, 0.354, (1.639, 23.3)),
    (1.052, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.74202, -4.225e-02, 6.4989e-02, -2.4717e-01, 2.9999e-01, -1.8373e-01, 0.0, 0.0),
    2: (3.4996, 9.3042e-04, -1.0056e-01, 2.1658e-01, -3.3927e-01, 1.4581e-01, 0.0, 0.0),
    4: (-82.524, -1.7807e-02, -1.4051e-01, 1.9369e-01, -3.3258e-01, 3.1566e-01, -1.9017e-01, 0.0),
    5: (-4.9981, 1.1484e-01, -8.7616e-01, 2.264e+00, -3.6739e+00, 3.0039e+00, -1.0048e+00, 0.0),
    7: (-31.452, -2.249e-01, -1.725e-01, 8.8896e-01, -1.7119e+00, 1.2425e+00, -2.7529e-01, 0.0),
    8: (-12.855, -3.3846e-01, 4.9586e-01, -7.6847e-01, 8.4059e-01, -5.9247e-01, 1.9365e-01, 0.0),
    9: (-8.0491, -4.3001e-02, -1.4434e-02, -2.6178e-02, -2.2685e-01, 5.0312e-01, -4.0756e-01, 1.1508e-01),
    10: (-1.0309, 2.9395e-01, -4.761e-01, 4.9297e-01, -3.5954e-01, 1.645e-01, -3.9241e-02, 3.6183e-03),
    11: (-90.0, -1.2312e-01, -9.6964e-02, 1.1928e-01, -4.9787e-02, 1.0827e-02, -1.2369e-03, 5.8764e-05),
    12: (-6.167, -1.3241e-01, 5.6184e-02, -1.8318e-02, 4.0975e-03, -5.9494e-04, 4.9544e-05, -1.7461e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10185125B2/embodiment-7")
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
