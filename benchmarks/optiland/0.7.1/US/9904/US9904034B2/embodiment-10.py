"""US9904034B2/embodiment-10: miniature camera lens, 4 elements, 3.23 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.23 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.648, 0.617, (1.544, 56)),
    (8.534, 0.415, None),
    (-2.361, 0.276, (1.65, 21.4)),
    (-4.086, 0.336, None),  # 5
    (-7.337, 0.803, (1.535, 55.8)),
    (-1.018, 0.271, None),
    (1.778, 0.308, (1.535, 55.8)),
    (0.667, 0.66, None),
    (INF, 0.28, (1.517, 64.2)),  # 10
    (INF, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.91514, 1.5842e-02, -2.2587e-02, 1.2326e-02, -7.9095e-02, 0.0, 0.0, 0.0),
    3: (-90.0, -6.5878e-02, -6.3303e-02, -1.5059e-01, 3.6709e-02, 0.0, 0.0, 0.0),
    4: (5.101, -1.826e-01, 2.6984e-02, -7.9126e-02, 3.3107e-01, -1.6172e-02, 0.0, 0.0),
    5: (5.6321, -8.8105e-02, -4.8775e-02, 3.0659e-01, -3.7363e-01, 4.1609e-01, -1.699e-01, 0.0),
    6: (3.0197, 9.9602e-02, -1.1785e-01, 9.5574e-02, -4.2194e-02, 9.058e-03, -7.4667e-04, 0.0),
    7: (-1.7857, 2.2922e-01, -2.2681e-01, 1.2845e-01, -3.1928e-02, 1.2191e-03, 7.3224e-04, -8.7491e-05),
    8: (-40.503, -4.7387e-03, -8.339e-02, 4.8518e-02, -1.2006e-02, 1.5489e-03, -1.0197e-04, 2.6811e-06),
    9: (-4.4212, -4.9825e-02, 1.9969e-03, 3.8947e-03, -1.5714e-03, 2.7269e-04, -2.1763e-05, 6.4339e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9904034B2/embodiment-10")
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
