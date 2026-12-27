"""US8441744B2/embodiment-4: miniature camera lens, 4 elements, 4.33 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.33 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.8404, 0.419, (1.544, 55.9)),  # 1
    (-6.3054, -0.085, None),
    (INF, 0.228, None),  # 3: stop
    (81.9672, 0.573, (1.544, 55.9)),
    (-4.8063, 0.574, None),  # 5
    (-0.6693, 0.483, (1.634, 23.8)),
    (-1.2761, 0.406, None),
    (2.16034, 1.35, (1.543, 56.5)),
    (11.7092, 1.0, None),
    (INF, 0.4, (1.516, 64.1)),  # 10
    (INF, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -8.36401e-02, -1.65856e-02, -5.80485e-02, -2.19445e-02, 1.97261e-02, 0.0, 0.0),
    2: (20.8532, -1.32167e-02, -7.59235e-02, -4.02171e-02, 3.55208e-02, 0.0, 0.0, 0.0),
    4: (-1.0, 1.13295e-01, -3.28605e-02, -8.47061e-02, 9.98757e-02, -2.84446e-02, 0.0, 0.0),
    5: (-38.2173, -1.47887e-02, -1.55913e-02, -6.82241e-02, 1.98242e-02, -7.95527e-03, 1.29402e-02, 0.0),
    6: (-1.95347, -1.87789e-01, 1.28567e-01, -9.73907e-04, -3.20033e-02, 1.28878e-02, 0.0, 0.0),
    7: (-1.01089, 4.69178e-02, 2.02097e-02, 1.79616e-02, 1.40435e-03, -2.7962e-03, -1.58698e-04, -1.21534e-08),
    8: (-8.32395, -6.7684e-03, 2.54808e-03, -6.335e-04, 1.05767e-04, -1.01653e-05, 5.098e-07, -1.38059e-08),
    9: (-1.0, -1.47002e-02, 2.1797e-03, -2.54821e-04, 1.23322e-05, -5.98197e-07, 1.70449e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441744B2/embodiment-4")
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
