"""US10310230B2/embodiment-4: camera lens, 5 elements, 11.39 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 11.39 / 2.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.835, 1.99, (1.545, 56.1)),  # 1
    (-5.514, -0.238, None),
    (INF, 0.396, None),  # 3: stop
    (-3.304, 0.23, (1.614, 26)),
    (7.402, 0.693, None),  # 5
    (3.178, 0.503, (1.661, 20.3)),
    (3.797, 0.333, None),
    (INF, -0.218, None),
    (4.477, 2.121, (1.661, 20.3)),
    (8.567, 0.743, None),  # 10
    (21.137, 0.627, (1.614, 26)),
    (6.132, 1.26, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 2.798, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.27774, -1.3951e-03, 3.7643e-04, -2.7402e-04, 6.0489e-05, -7.0975e-06, 0.0, 0.0),
    2: (-5.2376, 6.846e-03, 8.3951e-03, -1.3535e-02, 6.5606e-03, -1.4657e-03, 1.2775e-04, 0.0),
    4: (-1.3031, 3.5353e-02, -1.1655e-02, 6.5431e-04, 5.1757e-04, 2.0461e-04, -1.764e-04, 2.7451e-05),
    5: (-3.8958, -6.7959e-03, -1.1109e-02, 1.733e-02, -1.0058e-02, 3.7745e-03, -8.8014e-04, 9.0612e-05),
    6: (-6.5656, -3.7074e-02, 3.7409e-03, 6.5661e-03, -1.7311e-03, 1.006e-04, 1.1443e-05, 0.0),
    7: (-0.21228, -8.9092e-02, 9.491e-02, -6.4639e-02, 2.4549e-02, -4.6266e-03, 3.3674e-04, 0.0),
    9: (1.6774, -4.2436e-02, 8.3301e-02, -6.4276e-02, 2.4118e-02, -4.5556e-03, 3.3211e-04, 0.0),
    10: (4.1255, -5.0526e-03, 2.218e-02, -1.2033e-02, 4.028e-03, -9.0962e-04, 1.3495e-04, 0.0),
    11: (-0.030637, -7.6278e-02, 3.2145e-02, -9.3316e-03, 1.5195e-03, -4.9559e-06, 0.0, 0.0),
    12: (8.4251, -6.8457e-02, 2.4809e-02, -8.6326e-03, 1.8104e-03, -1.7787e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10310230B2/embodiment-4")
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
