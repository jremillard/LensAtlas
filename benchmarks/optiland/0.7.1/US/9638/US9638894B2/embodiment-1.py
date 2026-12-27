"""US9638894B2/embodiment-1: miniature camera lens, 5 elements, 4.43 mm, f/1.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.43 / 1.96

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.399, None),  # 1: stop
    (1.739, 0.95, (1.53, 55.8)),
    (-107.689, 0.035, None),
    (17.797, 0.25, (1.65, 21.5)),
    (3.126, 0.366, None),  # 5
    (20.441, 0.56, (1.583, 30.2)),
    (-16.061, 0.563, None),
    (61.904, 0.563, (1.639, 23.5)),
    (7.511, 0.096, None),
    (2.015, 0.9, (1.53, 55.8)),  # 10
    (1.608, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.508, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0037512, 3.6848e-03, -3.1035e-02, 7.9029e-02, -1.0293e-01, 6.5236e-02, -1.737e-02, 0.0),
    3: (-1.0, -9.0294e-02, 4.2594e-01, -8.7253e-01, 8.8804e-01, -4.7007e-01, 1.0003e-01, 0.0),
    4: (-90.0, -1.1135e-01, 4.8198e-01, -9.3827e-01, 9.6282e-01, -5.1746e-01, 1.141e-01, 0.0),
    5: (-41.417, 1.0975e-01, -3.5245e-02, -4.9575e-02, 1.4756e-01, -1.2966e-01, 4.7283e-02, 0.0),
    6: (-3.5955, -7.7263e-02, 5.1723e-02, -1.5589e-01, 2.2873e-01, -1.813e-01, 5.8617e-02, 0.0),
    7: (-90.0, -3.319e-02, -9.6424e-02, 1.3791e-01, -1.2873e-01, 7.474e-02, -2.5523e-02, 4.5425e-03),
    8: (-68.947, 9.5343e-02, -1.4742e-01, 7.3455e-02, -2.188e-02, -5.1405e-05, 9.0656e-04, 0.0),
    9: (-30.724, 1.0301e-02, -2.3333e-02, 6.3412e-03, -1.7112e-03, 3.8458e-04, -3.3367e-05, 0.0),
    10: (-2.6187, -2.3447e-01, 1.0724e-01, -3.0603e-02, 5.9532e-03, -7.3274e-04, 5.0479e-05, -1.4733e-06),
    11: (-1.1221, -1.8091e-01, 7.6484e-02, -2.5451e-02, 5.6232e-03, -7.5041e-04, 5.4047e-05, -1.5953e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-1")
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
