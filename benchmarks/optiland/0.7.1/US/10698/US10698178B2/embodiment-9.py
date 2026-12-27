"""US10698178B2/embodiment-9: miniature camera lens, 6 elements, 8.61 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 8.61 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-46.989, 0.25, (1.669, 19.4)),  # 1
    (-131.427, 0.02, None),
    (-86.006, 0.262, (1.544, 56)),
    (-200.0, 0.511, None),
    (INF, -0.491, None),  # 5: stop
    (2.507, 1.208, (1.544, 56)),
    (-7.499, 0.06, None),
    (-4.152, 0.446, (1.65, 21.8)),
    (3.381, 0.205, None),
    (1.673, 0.491, (1.669, 19.4)),  # 10
    (3.474, 1.932, None),
    (-2.454, 0.25, (1.544, 56)),
    (-5.864, 2.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.547, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, -1.3529e-02, 3.3758e-04, 1.0609e-03, -2.0772e-04, 0.0, 0.0, 0.0),
    2: (90.0, 1.6136e-02, -1.7753e-02, 7.7218e-03, -1.1237e-03, 0.0, 0.0, 0.0),
    3: (36.695, 3.2603e-02, -2.7916e-02, 1.1251e-02, -1.7293e-03, 0.0, 0.0, 0.0),
    4: (90.0, -1.5564e-02, 6.9253e-03, 1.4802e-03, -6.5683e-04, 0.0, 0.0, 0.0),
    6: (-0.7005, -1.5823e-02, 2.3231e-03, 1.0803e-03, -2.9949e-04, -3.1142e-05, 0.0, 0.0),
    7: (4.876, 1.0609e-01, -1.1474e-01, 5.0363e-02, -1.0579e-02, 8.6964e-04, 0.0, 0.0),
    8: (-0.93065, 1.4164e-01, -4.1677e-02, -3.491e-03, 4.2723e-03, -5.5062e-04, 0.0, 0.0),
    9: (-47.182, -8.0134e-02, 2.2582e-01, -1.371e-01, 3.5335e-02, -3.6446e-03, 0.0, 0.0),
    10: (-1.0779, -2.6075e-01, 2.6886e-01, -1.1293e-01, 5.883e-03, 1.7324e-02, -5.4874e-03, 0.0),
    11: (5.3579, -6.11e-02, -3.2009e-02, 1.9175e-01, -2.3197e-01, 1.3856e-01, -3.2553e-02, 0.0),
    12: (0.64811, -7.6884e-02, 4.0535e-02, -1.2454e-02, 5.0464e-03, -1.5633e-03, 3.1379e-04, -1.5523e-06),
    13: (7.9529, -6.7987e-02, 4.5038e-02, -2.5937e-02, 1.4873e-02, -6.2181e-03, 1.4976e-03, -1.4837e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698178B2/embodiment-9")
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
