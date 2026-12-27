"""US9753254B2/embodiment-7: miniature camera lens, 4 elements, 5.98 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.98 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.681, 0.669, (1.544, 55.9)),  # 1
    (44.326, 0.124, None),
    (INF, 0.035, None),  # 3: stop
    (-2.39, 0.25, (1.65, 21.4)),
    (-9.554, 0.825, None),  # 5
    (-9.923, 0.435, (1.583, 30.2)),
    (-3.381, 1.833, None),
    (-3.106, 0.287, (1.544, 55.9)),
    (13.33, 0.329, None),
    (INF, 0.52, (1.517, 64.2)),  # 10
    (INF, 0.598, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0568, 3.2176e-02, 3.8264e-03, -6.936e-04, 2.5023e-03, -1.6823e-03, 0.0),
    2: (90.0, 5.7163e-02, -1.2024e-02, -1.9149e-02, 5.2255e-03, 2.458e-03, 0.0),
    4: (-7.6638, 3.2168e-01, -3.2787e-01, 2.6446e-01, -1.4723e-01, 4.0998e-02, 0.0),
    5: (3.5, 3.6899e-01, -2.6372e-01, 1.9476e-01, -5.9266e-02, -3.7892e-03, 1.2019e-02),
    6: (2.3262, 1.3095e-02, -3.3437e-02, 1.2089e-02, -3.5038e-03, 5.096e-03, -4.4134e-03),
    7: (2.8531, -2.5111e-03, -1.3837e-02, -2.0809e-03, 2.6804e-03, 1.6294e-03, -2.4673e-03),
    8: (-4.5432, -1.8567e-01, 7.6961e-02, -2.3167e-02, -2.7796e-03, 7.4639e-03, -2.4913e-03),
    9: (76.497, -1.3895e-01, 8.0416e-02, -2.9361e-02, 3.6932e-03, 1.7858e-03, -6.4015e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-7")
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
